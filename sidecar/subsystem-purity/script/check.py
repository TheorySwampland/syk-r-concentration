"""Check the review files, bilingual formula pairs and numerical examples offline."""
import argparse
import csv
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import comb, log, prod, sqrt
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / "tex"
PDF = ROOT / "output" / "pdf"
DOCUMENTS = ("paper-zh", "paper-en", "significance-zh", "significance-en")
EXPECTED = {
    "thm:frame": "1.1", "thm:selection": "7.3", "eq:selected-cap": "7.2", "thm:band": "8.1",
    "eq:marginal": "1.7", "eq:preview": "1.10", "eq:selection-size": "7.3",
    "eq:band-rate": "8.1", "eq:syk-purity": "8.2", "eq:one": "8.5", "thm:fidelity": "9.3", "thm:lower": "10.1", "eq:raw": "11.1",
}


def require(test, message):
    if not test:
        raise SystemExit(message)


def check_manifest(path):
    root = path.parent
    items = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        target = root / name
        require(not target.is_symlink() and root in target.resolve().parents, name)
        require(sha256(target.read_bytes()).hexdigest() == expected, f"Digest mismatch in {name}")
        require(name not in items, f"Repeated entry {name}")
        items.add(name)
    print(f"{path.relative_to(ROOT)} matches {len(items)} files")
    return items


def argument(text, pos):
    while text[pos].isspace():
        pos += 1
    require(text[pos] == "{", "Expected a braced argument")
    start = pos + 1
    depth = 1
    while depth:
        pos += 1
        if text[pos] == "\\":
            pos += 1
            continue
        if text[pos] == "{":
            depth += 1
        elif text[pos] == "}":
            depth -= 1
    return text[start:pos], pos + 1


def signatures(text):
    inline = Counter(re.findall(r"\$([^$]*?)\$", text))
    keys = Counter(re.findall(r"\\(?:sref|tref|lref|ref|eqref|cite|arxiv)(?:\[.*?\])?\{(.*?)\}", text))
    return inline, keys


def check_source():
    bibkeys, citations = [], set()
    pairs = 0
    for path in sorted(TEX.glob("*.tex")):
        if path.stem == "style":
            continue
        text = path.read_text(encoding="utf-8")
        for marker in re.finditer(r"\\Bi\s*(?=\{)", text):
            zh, pos = argument(text, marker.end())
            en, _ = argument(text, pos)
            line = text.count("\n", 0, marker.start()) + 1
            require(signatures(zh) == signatures(en), f"Inline formula or reference mismatch at {path.name}, line {line}")
            pairs += 1
        bibkeys.extend(re.findall(r"\\bibitem\{([^}]+)\}", text))
        for group in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", text):
            citations.update(group.split(","))
    require(set(bibkeys) == citations and len(bibkeys) == len(citations), "Bibliography key mismatch")
    print(f"{pairs} bilingual passages agree on inline formulas and references, {len(bibkeys)} bibliography entries cited")
    for kind in ("paper", "significance"):
        zh = (TEX / f"{kind}-zh.tex").read_text(encoding="utf-8")
        en = (TEX / f"{kind}-en.tex").read_text(encoding="utf-8")
        require(r"\Chinesetrue" in zh and r"\Chinesefalse" in en, f"Check the language switch for {kind}")
        require(zh.replace(r"\Chinesetrue", r"\Chinesefalse") == en, f"Different content drivers for {kind}")


def pair_counts(word_length):
    """Count complete pairings by the number of pairs joining the two words."""
    def enumerate_pairs(positions):
        if not positions:
            yield 0
            return
        first = positions[0]
        for index, second in enumerate(positions[1:], 1):
            rest = positions[1:index] + positions[index+1:]
            for count in enumerate_pairs(rest):
                yield count + (first < word_length <= second)
    return Counter(enumerate_pairs(tuple(range(2 * word_length))))


def gaussian_moment(power):
    return 0 if power % 2 else prod(range(1, power, 2))


def check_values():
    note = (TEX / "significance.tex").read_text(encoding="utf-8")
    print("m   purity   fidelity")
    for m in (1, 2, 4, 8):
        q = 2*m-1
        purity = sqrt((2-2**(-1/m))**m-1)
        fidelity = 2*sqrt(1-((1+2**(-1/(2*q)))/2)**q)
        for number in (purity, fidelity):
            require(f"{number:.4f}" in note, f"Constant missing for m={m}")
        print(f"{m}   {purity:.4f}   {fidelity:.4f}")
    uniform = 2*sqrt(1-2**(-1/4))
    require(f"{uniform:.4f}" in note, "Uniform constant mismatch")
    b = Fraction(1, 2)
    require(((1+b*b)**2, (1+b)**2, b**2) == (Fraction(25, 16), Fraction(9, 4), Fraction(1, 4)), "Example mismatch")
    for degree in range(6):
        counts = pair_counts(degree)
        for k in range(2):
            require(counts[k] == gaussian_moment(degree+k)**2, "Pairing count mismatch")
    print("Two-mode thresholds and zero/one cross-pair counts through degree five agree")
    for m in range(1, 17):
        require(sum(comb(2*m, s) for s in range(2, 2*m+1, 2)) == 2**(2*m-1)-1, "Clifford count mismatch")
        require(sum(max(2, 2**(j-2))//2 for j in range(2, 2*m+1)) == 2**(2*m-2), "Projection count mismatch")
        threshold = sqrt(1-2**(-1/m))
        require(abs(m*log(1-threshold**2)+log(2)) < 1e-12, "Critical exponent mismatch")


def check_archive(entries):
    """Read the documents and recorded outputs without invoking any proof tool."""
    for name in entries:
        path = ROOT / name
        if path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        for url in re.findall(r"\]\(([^)\s]+)\)", text):
            if url.startswith(("https://", "#")):
                continue
            link = (path.parent / url.partition("#")[0]).resolve()
            require(link.exists() and ROOT in link.parents, f"Broken local link in {name} to {url}")
            if link.is_file():
                require(link.relative_to(ROOT).as_posix() in entries, f"Linked file outside manifest in {name}")
    modules = {key[5:-5].replace("/", ".") for key in entries if key.startswith("lean/") and key.endswith(".lean")}
    imports = {}
    for module in modules:
        path = ROOT / "lean" / (module.replace(".", "/") + ".lean")
        source = path.read_text(encoding="utf-8")
        require("Challenge" not in module, f"Unexpected module {module}")
        imports[module] = set()
        for dep in re.findall(r"^(?:public\s+)?(?:meta\s+)?import\s+([A-Za-z0-9_.]+)", source, re.M):
            if dep == "Mathlib" or dep.startswith("Mathlib."):
                continue
            require(dep in modules, f"Missing import of {dep} in {module}")
            imports[module].add(dep)
    require(imports.get("SYK.DeliveryAudit") == {"SYK"}, "Check the single-import audit")
    proof, pending = set(), {"SYK"}
    while pending:
        module = pending.pop()
        proof.add(module)
        pending.update(imports[module] - proof)
    audits = {m for m in modules if m.endswith("Audit")}
    require(proof.isdisjoint(audits) and modules == proof | audits, "Check the public import closure")
    records = {name for name in entries if name.startswith("lean/record/") and name.endswith("Audit.txt")}
    require(records == {"lean/record/" + m.split(".")[-1] + ".txt" for m in audits}, "Missing target record")
    for name in sorted(records):
        receipt = (ROOT / name).read_text(encoding="utf-8")
        stamp = re.search(r"^Source\s+(\S+)\s+SHA-256\s+([0-9a-f]{64})", receipt)
        require(stamp and re.search(r"^Status\s+Target built", receipt, re.M), f"Missing source or status in {name}")
        target, fingerprint = stamp.groups()
        require("lean/" + target in entries and Path(target).stem == Path(name).stem, f"Missing source for {name}")
        require(sha256((ROOT / "lean" / target).read_bytes()).hexdigest() == fingerprint, f"Stale record {name}")
    print(f"Local links, {len(proof)} modules in the public import and {len(records)} audit source digests checked")
    check_delivery()
    check_record_index(imports, audits)


def check_record_index(imports, audits):
    """Compare archived source and transcript fingerprints with the build indices."""
    folder = ROOT / "lean" / "record"

    def rows(name):
        with (folder / name).open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle, delimiter="\t"))

    sources = rows("Module.tsv")
    require({r["module"] for r in sources} == set(imports), "Source index differs from the recorded tree")
    for row in sources:
        module = row["module"]
        path = ROOT / "lean" / (module.replace(".", "/") + ".lean")
        require(sha256(path.read_bytes()).hexdigest() == row["sha256"], f"Index mismatch in {module}")
        require(set(row["local-imports"].split()) - {"-"} == imports[module], f"Import mismatch in {module}")
    receipts = rows("Receipt.tsv")
    require({r["module"] for r in receipts} == audits, "Incomplete transcript index")
    total = Counter()
    for row in receipts:
        entry = row["module"].split(".")[-1]
        data = (folder / (entry + ".txt")).read_bytes()
        require(sha256(data).hexdigest() == row["transcript-sha256"], f"Index mismatch in {entry}")
        total[entry] = int(row["axioms"])
        if entry == "DeliveryAudit":
            log = (folder / "Delivery.log").read_bytes()
            require(sha256(log).hexdigest() == row["log-sha256"], "Build log digest mismatch")
            require(data.split(b"\n\n", 1)[1].strip() in log, "Declaration output differs from the log")
    axioms = rows("Axiom.tsv")
    require(Counter(row["module"] for row in axioms) == total, "Axiom index counts differ")
    print(f"Source and transcript indices agree, {len(axioms)} saved axiom outputs, original delivery log matched")


def check_delivery():
    """Match saved text to the twenty queries. This does not execute Lean."""
    source = (ROOT / "lean/SYK/DeliveryAudit.lean").read_text(encoding="utf-8")
    record = (ROOT / "lean/record/DeliveryAudit.txt").read_text(encoding="utf-8")
    queries = re.findall(r"^#check @(\S+)", source, re.M)
    prints = re.findall(r"^#print axioms (\S+)", source, re.M)
    types = re.findall(r"^info: SYK/DeliveryAudit\.lean:\d+:0: @?(SYK\.[\w.]+) :", record, re.M)
    listed = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", record)
    require(len(set(queries)) == len(queries) == 20 and queries == prints == types == [n for n, _ in listed],
            "Unexpected declarations in the single-import record")
    for name, text in listed:
        axioms = {a.strip() for a in re.sub(r"\.\{u\}", "", text).split(",")}
        require(axioms == {"propext", "Classical.choice", "Quot.sound"}, f"Check recorded axioms of {name}")
    print("20 saved declaration names and axiom lists match the single-import audit")



def run(*command):
    return subprocess.check_output(command, text=True, encoding="utf-8")


def check_pdf(directory):
    for name in DOCUMENTS:
        path = directory / f"{name}.pdf"
        meta = run("pdfinfo", path)
        require("A4" in meta and "Title:" in meta, f"Page size or title missing in {name}")
        require(not re.search(r"^Author:[ \t]*\S", meta, re.M), f"Unexpected author in {name}")
        body = run("pdftotext", "-layout", path, "-")
        has_han = bool(re.search(r"[\u3400-\u9fff]", body))
        require(has_han == name.endswith("-zh"), f"Check the selected language of {name}")
        require(not any(mark in meta + body for mark in ("??", "\ufffd", "file://", "localhost")), f"Check text and metadata in {name}")
        require(not re.search(r"/(?:home|Users)/[^/]+/", meta + body), f"Local path in {name}")
        pages = int(re.search(r"^Pages:\s+(\d+)", meta, re.M).group(1))
        if name.startswith("significance"):
            require(pages == 2, f"Check note pagination for {name}")
        fonts = run("pdffonts", path).splitlines()[2:]
        require(fonts and all(line.split()[-5] == "yes" for line in fonts), f"Unembedded font in {name}")
        links = {line.split()[-1] for line in run("pdfinfo", "-url", path).splitlines()[1:] if line.strip()}
        source = (TEX / ("reference.tex" if name.startswith("paper") else "significance.tex")).read_text(encoding="utf-8")
        sources = {"https://arxiv.org/abs/" + key for key in re.findall(r"\\arxiv\{([^}]+)\}", source)}
        sources.update("https://doi.org/" + key for key in re.findall(r"\\doi\{([^}]+)\}", source))
        require(links == sources, f"Reference URL mismatch in {name}")
        print(f"{name} has {pages} pages, {len(fonts)} embedded fonts and {len(links)} source URLs")


def check_logs(directory):
    indexed = []
    for name in DOCUMENTS:
        log = (directory / f"{name}.log").read_text(encoding="utf-8", errors="replace")
        messages = re.findall(r"^.*(?:Warning:|Missing character|Overfull |Underfull |LaTeX Error|Undefined control sequence|^!).*$", log, re.M)
        require("Output written" in log and not messages, f"{name} log requires attention\n" + "\n".join(messages))
        if name.startswith("paper"):
            aux = (directory / f"{name}.aux").read_text(encoding="utf-8")
            labels = dict(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux, re.M))
            bibliography = dict(re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", aux, re.M))
            require(all(labels.get(label) == number for label, number in EXPECTED.items()), f"Review numbering in {name}")
            indexed.append((labels, bibliography))
    require(indexed[0] == indexed[1], "Article numbering differs between languages")
    print(f"Four clean logs, {len(indexed[0][0])} aligned labels and {len(indexed[0][1])} aligned citations")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compiled", action="store_true", help="Inspect freshly built PDFs, logs and numbering under tex/.aux")
    args = parser.parse_args()
    if not args.compiled:
        entries = check_manifest(ROOT / "SHA256SUMS")
        require(all(f"tex/{doc}.tex" in entries for doc in DOCUMENTS), "Missing source in manifest")
        check_manifest(PDF / "SHA256SUMS")
        check_archive(entries)
    check_source()
    check_values()
    check_pdf(TEX / ".aux" if args.compiled else PDF)
    if args.compiled:
        check_logs(TEX / ".aux")


if __name__ == "__main__":
    main()
