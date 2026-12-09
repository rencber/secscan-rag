#!/usr/bin/env python3
"""Score SecScan against the zero-day benchmark (benchmark/cases + truth.json).

Usage (from the rag/ folder):
  python benchmark/evaluate.py                # scan all cases, then score
  python benchmark/evaluate.py --fast         # pass --fast to scan.py
  python benchmark/evaluate.py --report benchmark/results/report.json   # only score

A finding is a true positive if it is in the right file, within +-2 lines of a
known bug, and its CWE is one of the accepted CWEs for that bug. Optional bugs
neither count as misses nor as false positives.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAG = HERE.parent


def locate(bug: dict, cases: Path) -> list[int]:
    """Line numbers of the bug: each 'match' fragment must occur exactly once."""
    if "lines" in bug:          # generated suites (Juliet) give line numbers directly
        return bug["lines"]
    lines = (cases / bug["file"]).read_text().splitlines()
    out = []
    for m in ([bug["match"]] if isinstance(bug["match"], str) else bug["match"]):
        hits = [i for i, l in enumerate(lines, 1) if m in l]
        if len(hits) != 1:
            sys.exit(f"[!] truth: '{m}' {len(hits)} kez bulundu ({bug['file']})")
        out.append(hits[0])
    return out


def near_any(f: dict, b: dict) -> bool:
    try:
        ln = int(f["line"])
    except (TypeError, ValueError):
        return False
    return any(abs(ln - x) <= 2 for x in b["lines"])


def norm(cwe) -> str:
    c = str(cwe).upper().strip()
    return c if c.startswith("CWE-") else f"CWE-{c}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", help="var olan scan JSON raporunu puanla (tarama yapma)")
    ap.add_argument("--fast", action="store_true")
    ap.add_argument("--suite", action="append", help="set klasoru (cases, suite2...). Varsayilan: hepsi")
    args = ap.parse_args()

    suites = args.suite or [d.name for d in sorted(HERE.iterdir()) if (d / "truth.json").exists()]
    tag = "_".join(suites)
    report = Path(args.report) if args.report else HERE / "results" / f"report_{tag}.json"
    if not args.report:
        report.parent.mkdir(exist_ok=True)
        findings = []
        for s in suites:
            part = report.with_name(f"report_{s}.md")
            cmd = [sys.executable, str(RAG / "scan.py"), str(HERE / s), "--out", str(part)]
            if args.fast:
                cmd.append("--fast")
            subprocess.run(cmd, check=True, cwd=RAG)
            findings += json.loads(part.with_suffix(".json").read_text())
        report.write_text(json.dumps(findings, ensure_ascii=False, indent=1))

    bugs, clean = [], []
    for s in suites:
        truth = json.loads((HERE / s / "truth.json").read_text())
        bugs += [dict(b, lines=locate(b, HERE / s)) for b in truth["bugs"]]
        clean += truth.get("clean_files", [])
    findings = json.loads(report.read_text())

    matched, fps = set(), []
    for f in findings:
        fname = Path(f["file"]).name
        # among bugs within tolerance and with an accepted CWE, take the CLOSEST one
        # (two bugs 1 line apart must not steal each other's finding)
        cand = [(min(abs(int(f["line"]) - x) for x in b["lines"]), i) for i, b in enumerate(bugs)
                if b["file"] == fname and near_any(f, b) and norm(f.get("cwe")) in b["cwe"]]
        hit = min(cand)[1] if cand else None
        if hit is None:
            # right line, different CWE: neither TP nor FP (counted separately)
            near = [b for b in bugs if b["file"] == fname and near_any(f, b)]
            fps.append((f, "yanlis CWE" if near else "yanlis alarm"))
        else:
            matched.add(hit)

    required = [i for i, b in enumerate(bugs) if not b.get("optional")]
    tp = [i for i in required if i in matched]
    opt = [i for i, b in enumerate(bugs) if b.get("optional") and i in matched]
    real_fp = [x for x in fps if x[1] == "yanlis alarm"]
    wrong_cwe = [x for x in fps if x[1] == "yanlis CWE"]

    out = ["# Sıfır Gün Benchmark Sonucu\n", "| Dosya | Satır | Beklenen | Durum |", "|---|---|---|---|"]
    for i, b in enumerate(bugs):
        st = "✅ bulundu" if i in matched else ("➖ opsiyonel" if b.get("optional") else "❌ kaçırıldı")
        out.append(f"| {b['file']} | {b['lines'][0]} | {b['cwe'][0]} – {b['desc']} | {st} |")
    if fps:
        out += ["", "## Eşleşmeyen bulgular", "| Dosya | Satır | CWE | Tür |", "|---|---|---|---|"]
        out += [f"| {Path(f['file']).name} | {f['line']} | {f.get('cwe')} | {kind} |" for f, kind in fps]
    precision = len(tp + opt) / max(1, len(tp) + len(opt) + len(real_fp))
    recall = len(tp) / max(1, len(required))
    out += ["", f"- **Recall (bulunan / zorunlu açık):** {len(tp)}/{len(required)} = {recall:.0%}",
            f"- **Precision (doğru bulgu / tüm bulgular):** {precision:.0%}  (yanlış alarm: {len(real_fp)}, doğru satır ama farklı CWE: {len(wrong_cwe)})",
            f"- **Temiz dosyada yanlış alarm:** {sum(1 for f, _ in real_fp if Path(f['file']).name in clean)}"]
    text = "\n".join(out)
    print(text)
    (HERE / "results" / f"score_{tag}.md").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
