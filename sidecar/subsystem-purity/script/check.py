"""Check the review files, bilingual formula pairs and numerical examples offline."""
import argparse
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
    "eq:one": "8.5", "thm:fidelity": "9.3", "thm:lower": "10.1", "eq:raw": "11.1",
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
    for module in modules:
        path = ROOT / "lean" / (module.replace(".", "/") + ".lean")
        source = path.read_text(encoding="utf-8")
        for dep in re.findall(r"^(?:public\s+)?(?:meta\s+)?import\s+([A-Za-z0-9_.]+)", source, re.M):
            require(dep in modules or dep == "Mathlib" or dep.startswith("Mathlib."), f"Missing import of {dep} in {module}")
    records = sorted(name for name in entries if name.startswith("lean/record/"))
    for name in records:
        receipt = (ROOT / name).read_text(encoding="utf-8")
        stamp = re.search(r"^Source\s+(\S+)\s+SHA-256\s+([0-9a-f]{64})", receipt)
        if stamp:
            target, fingerprint = stamp.groups()
            require("lean/" + target in entries, f"Missing source for {name}")
            require(sha256((ROOT / "lean" / target).read_bytes()).hexdigest() == fingerprint, f"Stale record {name}")
    print(f"Local links, imports of {len(modules)} packaged modules and source digests in {len(records)} archived records checked")


def run(*command):
    return subprocess.check_output(command, text=True, encoding="utf-8")


def check_pdf(directory):
    for name in DOCUMENTS:
        path = directory / f"{name}.pdf"
        meta = run("pdfinfo", path)
        require("A4" in meta and "Title:" in meta, f"Page size or title missing in {name}")
        require(not re.search(r"^Author:[ \t]*\S", meta, re.M), f"Unexpected author in {name}")
        body = run("pdftotext", "-layout", path, "-")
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
