#!/usr/bin/env python3
"""Agentic, offline zero-day scanner: recon -> retrieve -> check -> hunt -> verify -> report.

Usage:
  python scan.py path/to/file.c
  python scan.py path/to/project/ --out report.md
  python scan.py file.py --fast          # skip the open-ended HUNT pass
  python scan.py file.py --no-verify     # skip the second (verification) LLM pass

Agent steps for each source file:
  1. RECON    tools: regex marks risky sinks and attacker input sources;
              patterns that are safe by construction are filtered out in code
  2. RETRIEVE RAG lookup: the knowledge-base section for the sink's CWE plus the
              nearest sections by embedding (nomic-embed-text, cosine)
  3. CHECK    local LLM answers one focused question per sink: exploitable?
  4. HUNT     open-ended LLM pass per code window for logic / authz / zero-day
              bugs that regex cannot see
  5. VERIFY   a second LLM call confirms or rejects every candidate
  6. REPORT   Markdown + JSON
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

from ragcore import LLM_MODEL, chat, load_index, retrieve

LANG = {
    ".c": "C", ".h": "C", ".cc": "C++", ".cpp": "C++", ".hpp": "C++", ".py": "Python",
    ".js": "JavaScript", ".mjs": "JavaScript", ".ts": "TypeScript", ".jsx": "JavaScript",
    ".tsx": "TypeScript", ".php": "PHP", ".java": "Java", ".go": "Go", ".rb": "Ruby",
    ".rs": "Rust", ".cs": "C#", ".kt": "Kotlin", ".sh": "Shell",
}
SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__", "dist", "build", "vendor"}

# ----------------------------------------------------------------- step 1: recon tool
SINKS = [
    (r"\b(strcpy|strcat|sprintf|vsprintf|gets)\s*\(", "unbounded copy into buffer", "CWE-787"),
    (r"\bscanf\s*\(\s*\"[^\"]*%s", "scanf %s without width", "CWE-787"),
    (r"(?<![.\w])(memcpy|memmove|strncpy|read|recv)\s*\(", "memory copy / read with length", "CWE-787"),
    (r"\b(malloc|calloc|realloc|alloca)\s*\([^)]*[*+]", "arithmetic in allocation size", "CWE-190"),
    (r"\bfree\s*\(", "free (check use-after-free / double free)", "CWE-416"),
    (r"(?<![.\w])printf\s*\(\s*[a-zA-Z_][\w>.-]*\s*[,)]|\b(fprintf|syslog)\s*\(\s*\w+\s*,\s*[a-zA-Z_][\w>.-]*\s*[,)]", "non-literal format string", "CWE-134"),
    (r"\b(access|stat)\s*\(", "check before use (TOCTOU)", "CWE-367"),
    (r"\b(system|popen|execl|execlp|execvp|shell_exec|passthru|proc_open)\s*\(", "shell command execution", "CWE-78"),
    (r"\bos\.(system|popen)\s*\(|shell\s*=\s*True|child_process|\bexecSync\s*\(|\bexec\s*\(\s*['\"`]", "shell command execution", "CWE-78"),
    (r"Runtime\.getRuntime\(\)\.exec", "shell command execution", "CWE-78"),
    (r"\b(eval|exec|compile)\s*\(|new\s+Function\s*\(|vm\.run", "dynamic code evaluation", "CWE-94"),
    (r"render_template_string|Template\s*\(", "template built at runtime", "CWE-1336"),
    (r"(SELECT|INSERT|UPDATE|DELETE)\b[^\n]*(\+|%\s|\{|\$\{|\.\s*\$|f\")", "SQL built from strings", "CWE-89"),
    (r"\.(execute|query|raw|executeQuery|exec)\s*\(\s*(f[\"']|[\"'][^\"']*[\"']\s*(\+|%)|`)", "query built from strings", "CWE-89"),
    (r"innerHTML|outerHTML|document\.write|dangerouslySetInnerHTML|v-html|\|\s*safe\b|Markup\(", "raw HTML sink", "CWE-79"),
    (r"\b(open|send_file|sendFile|readFile|readFileSync|fopen|File)\s*\(", "file path operation", "CWE-22"),
    (r"extractall\s*\(|ZipEntry|getName\(\)", "archive extraction", "CWE-22"),
    (r"requests\.(get|post)|urlopen\s*\(|\bfetch\s*\(|axios\.|http\.get\(", "outbound request", "CWE-918"),
    (r"pickle\.loads?|yaml\.load\s*\((?![^)]*SafeLoader)|unserialize\s*\(|readObject\s*\(|marshal\.loads|torch\.load", "native deserialization", "CWE-502"),
    (r"resolve_entities\s*=\s*True|LIBXML_NOENT|DocumentBuilderFactory|xml\.dom\.minidom|xml\.sax", "XML parser", "CWE-611"),
    (r"(?i)(password|passwd|secret|api_?key|token)\s*[:=]\s*[\"'][^\"']{4,}[\"']", "hard-coded secret", "CWE-798"),
    (r"\bhashlib\.(md5|sha1)\b|\bMD5\b|\bDES\b|MODE_ECB|RC4", "weak crypto", "CWE-327"),
    (r"\brandom\.(randint|random|choice)|Math\.random|\brand\s*\(\)|java\.util\.Random", "non-cryptographic random", "CWE-338"),
    (r"verify\s*=\s*False|rejectUnauthorized\s*:\s*false|verify_signature\"?\s*:\s*False", "TLS / signature verification disabled", "CWE-295"),
    (r"\bredirect\s*\(", "redirect", "CWE-601"),
    (r"__proto__|Object\.assign\s*\(|\.merge\s*\(|setattr\s*\(|\*\*request\.", "mass assignment / prototype pollution", "CWE-915"),
    (r"for\s*\(\s*(const|let|var)\s+\w+\s+in\b", "recursive key copy (prototype pollution?)", "CWE-1321"),
    (r"findById\s*\(\s*req\.|\.get\s*\(\s*\w*_?id\s*\)|params\[?['\"]?id", "object fetched by user-supplied id (IDOR?)", "CWE-639"),
    (r"\.save\s*\(|move_uploaded_file", "file upload save", "CWE-434"),
    (r"debug\s*=\s*True", "debug mode", "CWE-489"),
]
SINK_RE = [(re.compile(p), why, cwe) for p, why, cwe in SINKS]


def provably_safe(cwe: str, code: str, lines: list[str], n: int) -> bool:
    """Cheap deterministic filter for C patterns that are safe by construction,
    so the small LLM is not asked about them (fewer false positives)."""
    if cwe == "CWE-787":
        # strcpy(dst, "literal") / strcat(dst, "literal")
        if re.search(r"\b(strcpy|strcat)\s*\(\s*[^,]+,\s*\"[^\"]*\"\s*\)", code):
            return True
        # recv(fd, buf, sizeof buf, ...) / memcpy(dst, src, sizeof dst) / read(fd, buf, sizeof(buf))
        m = re.search(r"\b(recv|read|memcpy|memmove|strncpy)\s*\(([^;]*)\)", code)
        if m:
            args = [a.strip() for a in m.group(2).split(",")]
            dst = args[1] if m.group(1) in ("recv", "read") else args[0]
            size = args[2] if len(args) > 2 else ""
            if dst and re.fullmatch(rf"sizeof\s*\(?\s*\*?{re.escape(dst.lstrip('&'))}\s*\)?", size):
                return True
    if cwe == "CWE-22":
        # sanitizer recognised in the 10 lines before the sink: canonicalise + base-dir check
        ctx = "\n".join(lines[max(0, n - 11):n])
        if re.search(r"realpath|\.resolve\(\)|getCanonicalPath|path\.resolve", ctx) and \
           re.search(r"is_relative_to|startswith|startsWith|commonpath|relative_to", ctx):
            return True
    if cwe == "CWE-416":
        m = re.search(r"\bfree\s*\(\s*([\w.>-]+)\s*\)", code)
        if m:
            var = re.escape(m.group(1))
            for later in lines[n:]:
                if re.match(r"^\}", later):          # end of the function
                    break
                if re.search(rf"\b{var}\s*=", later):  # re-assigned: later uses are fine
                    break
                if re.search(rf"\b{var}\b", later):    # used / freed again after free
                    return False
            return True
    return False


def recon(lines: list[str]) -> list[dict]:
    hits = []
    for n, line in enumerate(lines, 1):
        code = line.split("//")[0] if not line.lstrip().startswith("#!") else ""
        seen = set()
        for rx, why, cwe in SINK_RE:
            if cwe not in seen and rx.search(code) and not provably_safe(cwe, code, lines, n):
                seen.add(cwe)
                hits.append({"line": n, "hint": why, "cwe": cwe})
    return hits


# ----------------------------------------------------------------- taint-source tool
SOURCES = re.compile(
    r"request\.(args|form|json|data|files|values|cookies|headers|get_json)|req\.(query|body|params|cookies|headers)"
    r"|\$_(GET|POST|REQUEST|COOKIE|FILES|SERVER)|getParameter\(|sys\.argv|\bargv\[|input\(|\brecv\s*\(|\bread\s*\("
    r"|fgets\s*\(|getenv\s*\(|os\.environ|stdin|socket|@app\.route|app\.(get|post|put|delete)\(|router\.")


def taint_sources(lines: list[str]) -> list[str]:
    return [f"line {n}: {l.strip()[:100]}" for n, l in enumerate(lines, 1) if SOURCES.search(l)][:15]


def kb_for(cwe: str, query: str, chunks, vectors, k: int) -> list[dict]:
    """RAG lookup: exact CWE section first, then nearest neighbours by embedding."""
    exact = [c for c in chunks if cwe in c["cwe"]][:1]
    near = [r for r in retrieve(query, chunks, vectors, k=k + 1) if r not in exact]
    return (exact + near)[:k]


# ----------------------------------------------------------------- prompts
CHECK_SYS = """You are a senior application security auditor. You are given a code excerpt, one SUSPECT LINE flagged by a
static tool, the attacker-controlled input sources of the file, and reference patterns from a vulnerability knowledge base.
Decide if the SUSPECT LINE is really exploitable.
- attacker_controlled: true if data from a request, socket, packet, argv, file or user reaches the suspect line
  (directly or through variables). Data read from a network packet or request is ALWAYS attacker controlled.
- safe_pattern: true ONLY if the code uses a safe pattern for exactly this sink (parameterized query, argument list
  without shell, bounds check against the buffer size, realpath + base directory check, json instead of pickle...).
- Copying a string LITERAL (e.g. strcpy(x, "default")) that fits in the destination is safe: attacker_controlled=false.
- free() is NOT a bug by itself. It is vulnerable only if the same pointer is used or freed again AFTER the free
  on some path shown in the code. If nothing uses it afterwards, vulnerable=false.
- vulnerable = attacker_controlled AND NOT safe_pattern.
Answer ONLY with JSON:
{"reasoning": "<trace source -> sink in 1-2 sentences>", "attacker_controlled": true|false, "safe_pattern": true|false,
 "vulnerable": true|false, "cwe": "CWE-<id>", "title": "<short name>", "severity": "critical|high|medium|low",
 "fix": "<concrete fix>"}"""

HUNT_SYS = """You are a senior application security auditor hunting zero-day vulnerabilities that static tools miss:
missing authorization / IDOR, authentication bypass, business-logic flaws, prototype pollution, SSRF, race conditions,
integer overflows, unchecked lengths. The lines in ALREADY_FOUND are known; do not repeat them.
Report only concrete bugs where you can name the line and the attacker input. Use the reference patterns.
Answer ONLY with JSON: {"findings": [{"line": <int>, "cwe": "CWE-<id>", "title": "<short>",
 "severity": "critical|high|medium|low", "evidence": "<source -> sink>", "fix": "<fix>"}]}
If nothing new, answer {"findings": []}."""

VERIFY_SYS = """You are double-checking a security finding reported by another auditor. Confirm it if attacker-controlled data
can reach the reported line and no safe pattern prevents it. Reject it if the line is safe, uses only constants, or the
claim does not match the code.
Answer ONLY with JSON: {"reasoning": "<one sentence>", "verdict": "confirmed" | "rejected"}"""


def numbered(lines: list[str], start: int, end: int) -> str:
    return "\n".join(f"{i:>5} | {lines[i - 1]}" for i in range(start, end + 1))


def parse_json(text: str) -> dict:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", text, re.S)
        try:
            return json.loads(m.group(0)) if m else {}
        except json.JSONDecodeError:
            return {}


def truthy(v) -> bool:
    return v is True or str(v).strip().lower() in {"true", "yes", "1"}


# ----------------------------------------------------------------- agent loop per file
def scan_file(path: Path, chunks, vectors, args) -> list[dict]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    if not lines:
        return []
    lang = LANG.get(path.suffix.lower(), "unknown")
    hits = recon(lines)
    sources = taint_sources(lines)
    src_txt = "\n".join(sources) or "(none found by the tool; reason from the code)"
    print(f"\n[RECON]   {path}  ({lang}, {len(lines)} satir, {len(hits)} riskli nokta, {len(sources)} girdi kaynagi)")
    findings: list[dict] = []

    # --- step 2+3: targeted check of every recon hit (RAG + LLM)
    for h in hits:
        a, b = max(1, h["line"] - 15), min(len(lines), h["line"] + 6)
        refs = kb_for(h["cwe"], f"{h['hint']} {lang}\n{lines[h['line'] - 1].strip()}", chunks, vectors, k=2)
        ref_txt = "\n\n".join(r["text"][:1500] for r in refs)
        user = (f"REFERENCE PATTERNS:\n{ref_txt}\n\nATTACKER INPUT SOURCES IN FILE:\n{src_txt}\n\n"
                f"CODE ({lang}, {path.name}):\n{numbered(lines, a, b)}\n\n"
                f"SUSPECT LINE {h['line']}: `{lines[h['line'] - 1].strip()}`  (static tool says: {h['hint']}, {h['cwe']})")
        t = time.time()
        r = parse_json(chat(CHECK_SYS, user))
        vuln = truthy(r.get("vulnerable")) and not truthy(r.get("safe_pattern"))
        print(f"[CHECK]   satir {h['line']:>4} {h['cwe']:<9} RAG={refs[0]['heading'].split(':')[0]:<9} -> "
              f"{'ZAFIYET' if vuln else 'guvenli'} ({time.time() - t:.0f} sn)")
        if vuln:
            f = {"file": str(path), "line": h["line"], "cwe": r.get("cwe") or h["cwe"],
                 "title": r.get("title") or h["hint"], "severity": r.get("severity", "high"),
                 "evidence": r.get("reasoning", ""), "fix": r.get("fix", ""), "stage": "check"}
            if args.no_verify or verify(f, lines, lang, chunks, vectors):
                findings.append(f)

    # --- step 4: open-ended hunt for what regex cannot see (logic / authz / zero-day)
    if not args.fast:
        known = ", ".join(str(f["line"]) for f in findings) or "none"
        win = args.window
        for s in range(1, len(lines) + 1, win - 10):
            e = min(len(lines), s + win - 1)
            code = numbered(lines, s, e)
            refs = retrieve(f"{lang} authorization logic flaw IDOR prototype pollution SSRF\n{code[:1200]}", chunks, vectors, k=args.k)
            user = (f"REFERENCE PATTERNS:\n" + "\n\n".join(r["text"][:1200] for r in refs) +
                    f"\n\nATTACKER INPUT SOURCES:\n{src_txt}\n\nALREADY_FOUND lines: {known}\n\n"
                    f"CODE ({lang}, {path.name}, lines {s}-{e}):\n{code}")
            t = time.time()
            got = [f for f in parse_json(chat(HUNT_SYS, user)).get("findings", []) if isinstance(f, dict)]
            print(f"[HUNT]    satir {s}-{e}: {len(got)} yeni aday ({time.time() - t:.0f} sn)")
            for f in got:
                try:
                    ln = int(f.get("line", 0))
                except (TypeError, ValueError):
                    continue
                if not (s <= ln <= e) or any(abs(ln - x["line"]) <= 1 for x in findings):
                    continue
                f.update(file=str(path), line=ln, stage="hunt")
                if args.no_verify or verify(f, lines, lang, chunks, vectors):
                    findings.append(f)
            if e == len(lines):
                break
    return sorted(findings, key=lambda f: f["line"])


def verify(f: dict, lines: list[str], lang: str, chunks, vectors) -> bool:
    a, b = max(1, f["line"] - 12), min(len(lines), f["line"] + 8)
    refs = kb_for(str(f.get("cwe", "")).upper(), f"{f.get('title', '')} {f.get('evidence', '')}", chunks, vectors, k=1)
    user = (f"REFERENCE:\n{refs[0]['text'][:1200]}\n\nFINDING: {f.get('cwe')} {f.get('title')} at line {f['line']}\n"
            f"CLAIM: {f.get('evidence')}\n\nCODE ({lang}):\n{numbered(lines, a, b)}")
    v = parse_json(chat(VERIFY_SYS, user))
    ok = str(v.get("verdict", "")).lower().startswith("confirm")
    print(f"[VERIFY]  satir {f['line']:>4} {f.get('cwe')}: {'ONAYLANDI' if ok else 'reddedildi'} - {v.get('reasoning', '')[:90]}")
    return ok


def collect(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    return sorted(p for p in target.rglob("*")
                  if p.is_file() and p.suffix.lower() in LANG and not (set(p.parts) & SKIP_DIRS))


SEV_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}


def to_markdown(findings: list[dict], files: list[Path], secs: float) -> str:
    out = [f"# SecScan RAG Raporu\n",
           f"- Model: `{LLM_MODEL}`  \n- Taranan dosya: {len(files)}  \n- Bulgu: **{len(findings)}**  \n- Sure: {secs:.0f} sn\n"]
    if not findings:
        out.append("Zafiyet bulunamadi.")
    for i, f in enumerate(sorted(findings, key=lambda f: (SEV_ORDER.get(str(f.get('severity')).lower(), 9), f["file"], f["line"])), 1):
        out.append(f"## {i}. [{str(f.get('severity', '?')).upper()}] {f.get('cwe', '?')} - {f.get('title', '')}\n"
                   f"- Konum: `{f['file']}:{f['line']}`\n- Kanit: {f.get('evidence', '')}\n- Duzeltme: {f.get('fix', '')}\n")
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description="Offline RAG + LLM zero-day scanner (Ollama)")
    ap.add_argument("target", help="kaynak dosya veya klasor")
    ap.add_argument("--out", help="Markdown rapor dosyasi (JSON da yaninda yazilir)")
    ap.add_argument("--fast", action="store_true", help="sadece recon'un isaretledigi pencereleri analiz et")
    ap.add_argument("--no-verify", action="store_true", help="dogrulama adimini atla")
    ap.add_argument("--window", type=int, default=80, help="pencere boyu (satir)")
    ap.add_argument("-k", type=int, default=4, help="RAG'dan alinacak parca sayisi")
    args = ap.parse_args()

    target = Path(args.target)
    if not target.exists():
        sys.exit(f"[!] Bulunamadi: {target}")
    chunks, vectors = load_index()
    files = collect(target)
    print(f"[*] Model: {LLM_MODEL} | {len(files)} dosya | RAG: {len(chunks)} parca")
    t = time.time()
    findings = []
    for p in files:
        findings += scan_file(p, chunks, vectors, args)
    report = to_markdown(findings, files, time.time() - t)
    print("\n" + report)
    if args.out:
        Path(args.out).write_text(report, encoding="utf-8")
        Path(args.out).with_suffix(".json").write_text(json.dumps(findings, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[+] Rapor: {args.out}")


if __name__ == "__main__":
    main()
