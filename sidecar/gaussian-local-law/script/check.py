"""Offline checks for the review files. No numerical spectrum or proof assistant is used."""

from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

BASE = Path(__file__).resolve().parents[1]
TEX = BASE / "tex"
DOCUMENTS = ("paper-en", "paper-zh", "significance-en", "significance-zh")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def command(*args):
    return subprocess.check_output(args, cwd=BASE, text=True, encoding="utf-8")


def argument(source, start):
    while source[start].isspace():
        start += 1
    require(source[start] == "{", "Expected a braced language argument")
    depth, pos = 1, start + 1
    while depth:
        if source[pos] == "\\":
            pos += 2
            continue
        if source[pos] == "{":
            depth += 1
        elif source[pos] == "}":
            depth -= 1
        pos += 1
    return source[start + 1:pos - 1], pos


def tokens(fragment):
    math = re.findall(r"\$([^$]*)\$", fragment)
    require(2 * len(math) == fragment.count("$"), "Unpaired math delimiter")
    math = [re.sub(r"\s+", "", f) for f in math]
    refs = re.findall(r"\\(?:[slt]?ref|eqref|cite|arxiv)(?:\[[^]]*\])?\{([^}]*)\}", fragment)
    # Word order can differ. Multiplicities matter in each passage.
    return Counter(math), Counter(refs)


def source_checks():
    chunks = []
    count, formulas = 0, 0
    for name in ("paper", "significance"):
        body = (TEX / (name + ".tex")).read_text()
        components = re.findall(r"\\input\{([^}]+)\}", body)
        for source in [name] + components:
            file = TEX / (source + ".tex")
            tex = file.read_text()
            chunks.append(tex)
            for match in re.finditer(r"\\Bi\b", tex):
                chinese, end = argument(tex, match.end())
                english, _ = argument(tex, end)
                count += 1
                z, e = tokens(chinese), tokens(english)
                location = f"{file.name} line {tex[:match.start()].count(chr(10)) + 1}"
                require(z == e, f"Different math or references in {location}\n{z}\n{e}")
                require(not re.search(r"[\u3400-\u9fff]", english), f"Chinese in English in {location}")
                formulas += sum(z[0].values())
        for lang in ("zh", "en"):
            entry = (TEX / f"{name}-{lang}.tex").read_text()
            require(r"\Chinese" + ("true" if lang == "zh" else "false") in entry, "Language switch")
            require(r"\Brief" + ("true" if name == "significance" else "false") in entry, "Type switch")
            require(r"\input{" + name + "}" in entry, "Document input")
    body = "\n".join(chunks)
    labels = re.findall(r"\\label\{([^}]+)\}", body)
    uses = re.findall(r"\\(?:[slt]?ref|eqref)\{([^}]+)\}", body)
    items = re.findall(r"\\bibitem\{([^}]+)\}", body)
    citations = re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}", body)
    cited = {item for group in citations for item in group.split(",")}
    require(len(labels) == len(set(labels)) and set(uses) <= set(labels), "Labels or references")
    require(len(items) == len(set(items)) and cited == set(items), "Bibliography and citation keys")
    print(f"{count} paired passages, {formulas} inline expressions per language, "
          f"{len(labels)} labels, {len(items)} bibliography entries")
    return set(labels), items


def algebra_checks():
    """Small exact sanity checks of numerical factors, separate from the proof."""
    from math import comb, factorial

    for n in (10, 18, 26, 50, 98):
        denominator = n * (n - 1) * (n - 2) * (n - 3)
        for minus in range(n + 1):
            x = n - 2 * minus
            direct = sum((-1)**j * comb(minus, j) * comb(n - minus, 4 - j)
                         for j in range(5))
            numerator = x**4 - (6*n - 8)*x*x + 3*n*(n - 2)
            require(numerator * comb(n, 4) == direct * denominator, "Quartic channel")
        odd = 4 * (comb(n-4, 3) + comb(n-4, 1))
        x = n - 8
        numerator = x**4 - (6*n - 8)*x*x + 3*n*(n - 2)
        require(24 * (comb(n, 4) - 2*odd) == numerator, "Odd intersections against one quartet")
        for common in (0, 2, 4):
            grade = 8 - 2 * common
            # Ordered quartet pairs per output monomial in the Hessian.
            multiplicity = comb(n - grade, common) * comb(grade, 4 - common)
            require(multiplicity * comb(n, grade) ==
                    comb(n, 4) * comb(4, common) * comb(n - 4, 4 - common), "Grade count")
    require(2 * factorial(4)**2 == 1152, "Square of the fourth cumulant")
    print("Finite checks of the quartic polynomial, overlap counts and profile coefficient passed")


def public_urls(name):
    source = (TEX / ("reference.tex" if name.startswith("paper") else "significance.tex")).read_text()
    ids = re.findall(r"\\arxiv\{([^}]+)\}", source)
    require(all(re.fullmatch(r"\d{4}\.\d{4,5}v\d+", key) for key in ids), "Unpinned arXiv item")
    urls = set(re.findall(r"\\href\{([^}]+)\}", source))
    urls.update(f"https://arxiv.org/abs/{key}" for key in ids)
    require(all(url.startswith("https://") for url in urls), "Unexpected link scheme")
    return urls


def inspect_pdf(directory, name):
    file = directory / (name + ".pdf")
    chi = name.endswith("-zh")
    paper = name.startswith("paper-")
    info = command("pdfinfo", "-enc", "UTF-8", file)
    fields = dict(re.findall(r"^([A-Za-z ]+):[ \t]*(.*?)$", info, re.M))
    title = ("固定四次 SYK 模型的高斯介观局部律" if chi else
             "A mesoscopic Gaussian local law for the quartic SYK model")
    if not paper:
        title = ("重要性说明 | " if chi else "Significance | ") + title
    require(fields["Title"] == title and not fields.get("Author") and
            not fields.get("Keywords") and fields["Creator"] == "XeLaTeX", f"{name} metadata")
    for key in ("JavaScript", "Encrypted", "Custom Metadata", "Metadata Stream"):
        require(fields[key] == "no", f"Unexpected {key} in {name}")
    pages = int(fields["Pages"])
    require(pages > 1 if paper else pages == 1, f"Page count for {name}")
    require(command("pdfdetach", "-list", file).startswith("0 "), f"Attachment in {name}")
    urls = {line.split()[-1] for line in command("pdfinfo", "-url", file).splitlines()[1:]
            if line.strip()}
    require(urls == public_urls(name), f"Hyperlinks in {name}: {urls ^ public_urls(name)}")
    fonts = command("pdffonts", file).splitlines()[2:]
    require(fonts and all(line.split()[-5:-3] == ["yes", "yes"] for line in fonts),
            f"Fonts must be embedded subsets in {name}")
    content = unicodedata.normalize("NFKC", command("pdftotext", "-enc", "UTF-8", file, "-"))
    require("\ufffd" not in content and "??" not in content, f"Text extraction for {name}")
    require(not re.search(r"/(?:Users|home|private)/|file:/+|\b[\w.-]+@[\w.-]+\.\w+",
                          info + content), f"Local or personal data in {name}")
    require(bool(re.search(r"[\u3400-\u9fff]", content)) == chi, f"Language in {name}")
    compact = re.sub(r"\s+", "", content)
    require("高斯介观局部律" in compact if chi else "mesoscopicGaussianlocallaw" in compact,
            f"Title extraction in {name}")
    headings = ("1.1", "1.2", "2.2") if paper else ("1.1", "2.2")
    for number in headings:
        require(("定理" if chi else "Theorem") + number in compact, f"Theorem {number} in {name}")
    if paper:
        require(("参考文献" if chi else "References") in compact, f"References in {name}")
    print(f"{name}   {pages:2d} page(s)   {len(urls):2d} public links   {len(fonts):2d} fonts")
    return compact


def log_checks(directory, name, labels, items):
    log = (directory / (name + ".log")).read_text(errors="replace")
    defects = re.findall(r"^.*(?:^! |Warning:|Overfull|Underfull|Missing character:|"
                         r"Undefined control sequence|Rerun to get|Fatal error).*$", log, re.M)
    require(not defects and "Output written on " in log, f"{name} log: {defects[:5]}")
    aux = (directory / (name + ".aux")).read_text()
    numbers = dict(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux, re.M))
    biblio = re.findall(r"^\\bibcite\{([^}]+)\}\{(\d+)\}", aux, re.M)
    if name.startswith("paper-"):
        require(numbers.keys() == labels, f"Compiled labels in {name}")
        require(biblio == [(key, str(i+1)) for i, key in enumerate(items)],
                f"Compiled references in {name}")
        for key, number in {"thm:exact": "1.1", "thm:fine": "1.2", "thm:radial": "2.2",
                            "eq:cdf": "2.3", "eq:boundary": "9.1", "eq:pointprocess": "9.2"}.items():
            require(numbers[key] == number, f"Number of {key} in {name}")
    return numbers, biblio


def manifest_checks():
    path = BASE / "SHA256SUMS"
    recorded = set()
    for line in path.read_text().splitlines():
        digest, relative = line.split("  ", 1)
        file = BASE / relative
        require(re.fullmatch(r"[0-9a-f]{64}", digest) and not Path(relative).is_absolute() and
                ".." not in Path(relative).parts and file.resolve().is_relative_to(BASE) and
                relative not in recorded, "Invalid manifest entry")
        require(sha256(file.read_bytes()).hexdigest() == digest, f"Digest of {relative}")
        recorded.add(relative)
    expected = {"README.md", "NOTICE.md", "mapping.md", "comparison.md",
                "script/reproduce.sh", "script/check.py"}
    expected.update(f"output/pdf/{name}.pdf" for name in DOCUMENTS)
    expected.update("tex/" + f.name for f in TEX.glob("*.tex") if f.name != "optional-theorem.tex")
    require(recorded == expected, f"Manifest contents: {recorded ^ expected}")
    for relative in sorted(r for r in recorded if r.endswith(".md")):
        for link in re.findall(r"\]\(([^)]*)\)", (BASE / relative).read_text()):
            if not link.startswith(("https://", "#")):
                require(link.split("#")[0] in recorded | {"SHA256SUMS"}, f"Link in {relative}: {link}")
    print(f"{len(recorded)} manifest entries verified")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--compiled", action="store_true",
                        help="check freshly built PDFs, logs and numbering under tex/.aux")
    parser.add_argument("--compare", action="store_true",
                        help="compare rebuilt text with delivered PDF text, ignoring whitespace")
    args = parser.parse_args()
    if args.compare and not args.compiled:
        parser.error("--compare requires --compiled")
    if not args.compiled or args.compare:
        manifest_checks()
    labels, items = source_checks()
    algebra_checks()
    output = BASE / "output" / "pdf"
    directory = TEX / ".aux" if args.compiled else output
    numbering = {}
    for name in DOCUMENTS:
        content = inspect_pdf(directory, name)
        if args.compiled:
            numbering[name] = log_checks(directory, name, labels, items)
        if args.compare:
            require(content == inspect_pdf(output, name), f"Rebuilt text differs in {name}")
    if args.compiled:
        for stem in ("paper", "significance"):
            require(numbering[stem + "-en"] == numbering[stem + "-zh"],
                    f"Numbering mismatch in {stem}")
        print("Compilation logs, label numbers and bibliography order checked in both languages")
    if args.compare:
        print("Normalized PDF text matches the review copies")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
