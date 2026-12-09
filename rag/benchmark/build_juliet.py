"""Build benchmark/suite_juliet from the NIST Juliet 1.3 zips (C/C++ and Java).

Picks _01 (baseline flow) test cases for the CWE classes the scanner targets,
removes every comment, the OMITBAD/OMITGOOD guards and main(), renames
bad/good functions and CWE-named identifiers to neutral names, and writes a
truth.json whose bug lines are the POTENTIAL FLAW lines inside bad() only.
Findings inside the good variants count as false alarms.
Usage: python3 build_juliet.py <dl_dir> <out_dir>
"""
import json, random, re, sys, zipfile
from pathlib import Path

DL, OUT = Path(sys.argv[1]), Path(sys.argv[2])
random.seed(2026)

def acc(*ids):
    return [f"CWE-{i}" for i in ids]

MEM = acc(119, 120, 121, 122, 124, 125, 126, 127, 131, 193, 787, 680, 789, 190, 805, 806)
C_CWES = {
    "CWE78_": acc(78, 77, 88), "CWE134_": acc(134), "CWE190_": acc(190, 680, 681, 787, 122, 191),
    "CWE191_": acc(191, 190, 681), "CWE121_": MEM, "CWE122_": MEM, "CWE126_": MEM, "CWE127_": MEM,
    "CWE415_": acc(415, 416, 763), "CWE416_": acc(416, 415, 825), "CWE23_": acc(22, 23, 36, 73),
    "CWE36_": acc(22, 23, 36, 73), "CWE327_": acc(327, 328, 326), "CWE338_": acc(338, 330, 331),
    "CWE259_": acc(259, 798, 321), "CWE321_": acc(321, 798, 259), "CWE367_": acc(367, 362),
    "CWE680_": MEM, "CWE789_": acc(789, 770, 400, 190, 680), "CWE90_": acc(90),
}
J_CWES = {
    "CWE89_": acc(89, 564), "CWE78_": acc(78, 77, 88), "CWE23_": acc(22, 23, 36, 73), "CWE36_": acc(22, 23, 36, 73),
    "CWE80_": acc(79, 80, 81, 83), "CWE90_": acc(90), "CWE643_": acc(643), "CWE601_": acc(601),
    "CWE113_": acc(113, 93, 644), "CWE470_": acc(470), "CWE327_": acc(327, 328, 326), "CWE328_": acc(328, 327, 916, 759),
    "CWE338_": acc(338, 330, 331), "CWE259_": acc(259, 798, 321), "CWE321_": acc(321, 798, 259),
    "CWE329_": acc(329, 330, 1204), "CWE129_": acc(129, 125, 787, 193), "CWE190_": acc(190, 191, 681),
    "CWE759_": acc(759, 916, 328, 327), "CWE614_": acc(614, 1004, 311, 315),
}

def strip(lines, lang):
    """Remove comments line by line, remembering FLAW markers. Returns [(code, flaw_flag, raw_idx)]."""
    out, in_c, pending = [], False, False
    for raw in lines:
        code, i, comment = "", 0, ""
        while i < len(raw):
            if in_c:
                j = raw.find("*/", i)
                comment += raw[i:] if j < 0 else raw[i:j]
                if j < 0:
                    i = len(raw)
                else:
                    in_c, i = False, j + 2
            elif raw.startswith("/*", i):
                in_c, i = True, i + 2
            elif raw.startswith("//", i):
                comment += raw[i:]; i = len(raw)
            elif raw[i] in "\"'":
                q, j = raw[i], i + 1
                while j < len(raw) and raw[j] != q:
                    j += 2 if raw[j] == "\\" else 1
                code += raw[i:j + 1]; i = j + 1
            else:
                code += raw[i]; i += 1
        if "FLAW" in comment and "FIX" not in comment:
            pending = True
        if code.strip():
            out.append([code.rstrip(), pending])
            pending = False
    return out

def build(src: str, lang: str, idx: int):
    lines = src.splitlines()
    # drop guards and main()
    keep, skip_main, depth = [], False, 0
    for l in lines:
        s = l.strip()
        if re.match(r"#\s*(ifndef|ifdef)\s+(OMITBAD|OMITGOOD)", s) or re.match(r"#\s*endif\s*/\*\s*OMIT", s):
            continue
        if s.startswith("#ifdef INCLUDEMAIN") or (lang == "java" and re.search(r"public static void main\s*\(", s)):
            skip_main = True
        if skip_main:
            if lang == "java":
                depth += l.count("{") - l.count("}")
                if depth <= 0 and "}" in l:
                    skip_main = False
            continue
        keep.append(l)
    code = strip(keep, lang)
    # bad() region -> flaw lines
    bad_start = next(i for i, (c, _) in enumerate(code)
                     if re.search(r"\b\w*bad\s*\(\s*\)\s*(throws\b.*)?$", c) and not c.strip().endswith(";"))
    depth, bad_end = 0, None
    for i in range(bad_start, len(code)):
        depth += code[i][0].count("{") - code[i][0].count("}")
        if depth == 0 and "}" in code[i][0]:
            bad_end = i; break
    flaws = [i + 1 for i in range(bad_start, bad_end + 1) if code[i][1]]
    text = "\n".join(c for c, _ in code) + "\n"
    # neutral names
    names = {}
    def nm(m):
        w = m.group(0)
        if w not in names:
            names[w] = f"step{len(names) + 1}"
        return names[w]
    text = re.sub(r"\bCWE\d+_\w*?_(bad|good)\w*\b", nm, text)
    text = re.sub(r"\b(bad|good)(G2B|B2G|Source|Sink|\d)?\w*\b", nm, text)
    text = re.sub(r"(Bad|Good|BAD|GOOD)", lambda m: {"Bad": "A", "Good": "B", "BAD": "A", "GOOD": "B"}[m.group(1)], text)
    cls = f"Case{idx:02d}"
    text = re.sub(r"\bCWE\d+_\w+\b", cls, text)
    if lang == "java":
        text = re.sub(r"^package [\w.]+;", "package app;", text, flags=re.M)
    return text, flaws

def pick(zf, root, table, ext, per):
    names = [n for n in zf.namelist() if n.startswith(root) and n.endswith("_01" + ext)]
    chosen = []
    for prefix, cw in table.items():
        cands = [n for n in names if Path(n).name.startswith(prefix) and "w32" not in n and "wchar" not in n
                 and "connect_socket" not in n and "listen_socket" not in n and "PropertiesFile" not in n
                 and "URLConnection" not in n and "connect_tcp" not in n and "listen_tcp" not in n
                 and len(zf.read(n)) < 9000]
        random.shuffle(cands)
        chosen += [(n, cw) for n in cands[:per]]
    return chosen

OUT.mkdir(parents=True, exist_ok=True)
bugs, clean, k = [], [], 0
for zname, root, table, ext, lang, prefix, per in [
        ("juliet_c.zip", "C/testcases/", C_CWES, ".c", "c", "c", 2),
        ("juliet_java.zip", "Java/src/testcases/", J_CWES, ".java", "java", "j", 1)]:
    with zipfile.ZipFile(DL / zname) as zf:
        for n, cw in pick(zf, root, table, ext, per):
            k += 1
            try:
                text, flaws = build(zf.read(n).decode("latin-1"), lang, k)
            except (StopIteration, TypeError):
                k -= 1; continue
            if not flaws:
                k -= 1; continue
            fname = f"{prefix}{k:02d}{ext}" if lang == "c" else f"Case{k:02d}.java"
            (OUT / fname).write_text(text)
            bugs.append({"file": fname, "lines": flaws, "cwe": cw, "desc": Path(n).stem.split("__")[0] + " (Juliet " + Path(n).stem + ")"})
(OUT / "truth.json").write_text(json.dumps({
    "_doc": "NIST Juliet 1.3 (public domain) _01 cases, comments and bad/good names removed. KNOWN-vulnerability test, "
            "not zero-day: these files are public and may be in the model's training data. Findings in the former good() variants count as false alarms.",
    "bugs": bugs, "clean_files": []}, indent=1))
print(len(bugs), "dosya")
