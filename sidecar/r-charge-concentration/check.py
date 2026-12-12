"""Check the bilingual source, delivered PDF hashes and optional local build."""

from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from arithmetic import check_constant, check_example, check_projection


ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"
PDF = ROOT / "output" / "pdf"
STEMS = ("paper-en", "paper-zh", "significance-en", "significance-zh")


def group(source, pos):
    """Read one braced argument in this manuscript's two-language notation."""
    while source[pos].isspace():
        pos += 1
    assert source[pos] == "{"
    depth = 1
    start = pos = pos + 1
    while depth:
        if source[pos] == "\\":
            pos += 2
            continue
        depth += (source[pos] == "{") - (source[pos] == "}")
        pos += 1
    return source[start:pos - 1], pos


def inline_items(source):
    assert source.count("$") % 2 == 0
    math = re.findall(r"\$[^$]*\$", source)
    keys = re.findall(r"\\(ref|eqref|cite)(?:\[[^]]+\])?\{([^}]+)\}", source)
    return Counter(math), Counter(keys)


def tex_inputs():
    """Follow only explicit inputs reachable from the four entry points."""
    seen = set()
    todo = list(STEMS)
    while todo:
        name = todo.pop()
        if name in seen:
            continue
        assert re.fullmatch(r"[a-z-]+", name), name
        seen.add(name)
        source = (TEX / (name + ".tex")).read_text(encoding="utf-8")
        todo.extend(re.findall(r"\\input\{([^}]+)\}", source))
    return [TEX / (name + ".tex") for name in sorted(seen)]


def review_copy():
    sources = ("README.md", "EVIDENCE.md", "PRIOR.md", "NOTICE.md", "reproduce.sh",
               "arithmetic.py", "check.py", "quintic.c")
    paths = [ROOT / f for f in sources] + tex_inputs()
    paths += [PDF / (stem + ".pdf") for stem in STEMS] + [PDF / "SHA256SUMS"]
    archive = ROOT / "output" / "review.zip"
    with ZipFile(archive, "w") as bundle:
        for path in paths:
            assert path.is_file() and not path.is_symlink(), path
            info = ZipInfo("r-charge-concentration/" + path.relative_to(ROOT).as_posix(),
                           date_time=(2026, 12, 12, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (0o100755 if path.suffix == ".sh" else 0o100644) << 16
            bundle.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(archive) as bundle:
        assert bundle.testzip() is None
        assert len(bundle.namelist()) == len(paths)
    print(f"Review archive with {len(paths)} files, SHA-256 {sha256(archive.read_bytes()).hexdigest()}.")


def bilingual():
    blocks = formulas = references = 0
    for path in tex_inputs():
        source = path.read_text(encoding="utf-8")
        for match in re.finditer(r"\\bi(?=\s*\{)", source):
            en, pos = group(source, match.end())
            zh, _ = group(source, pos)
            math, keys = inline_items(en)
            assert (math, keys) == inline_items(zh), (path.name, match.start())
            blocks += 1
            formulas += sum(math.values())
            references += sum(keys.values())
    assert blocks > 0
    print(f"Paired text blocks = {blocks}, inline formulas = {formulas}, reference calls = {references}.")


def delivered():
    lines = (PDF / "SHA256SUMS").read_text(encoding="ascii").splitlines()
    manifest = {name: digest for digest, name in (line.split() for line in lines)}
    assert len(lines) == len(STEMS) and set(manifest) == {s + ".pdf" for s in STEMS}
    for name, digest in manifest.items():
        assert sha256((PDF / name).read_bytes()).hexdigest() == digest, name
    print("All four delivered PDF hashes match.")


def built(stem):
    base = TEX / ".aux" / stem
    log = base.with_suffix(".log").read_text(encoding="utf-8", errors="replace")
    pattern = (r"Missing character:|Overfull \\[hv]box|undefined references|multiply defined|"
               r"(?:Citation|Reference) .+ undefined|^! |TeX Error:|^LaTeX Warning:|^Package .+ Warning:")
    assert not re.search(pattern, log, re.I | re.M), stem
    assert base.with_suffix(".pdf").read_bytes().startswith(b"%PDF-")
    aux = base.with_suffix(".aux").read_text(encoding="utf-8")
    labels = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux, re.M)
    bib = re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", aux, re.M)
    cited = {key for entry in re.findall(r"^\\citation\{([^}]+)\}", aux, re.M)
             for key in entry.split(",")}
    assert len(dict(labels)) == len(labels)
    assert set(dict(bib)) == cited and cited, stem
    if stem.startswith("paper"):
        assert dict(labels)["thm:main"] == "1.1" and dict(labels)["eq:log"] == "A.1"
    return labels, bib


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions to run these checks.")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="also inspect tex/.aux after typesetting")
    parser.add_argument("--same-pdf", action="store_true",
                        help="also require local PDFs to match delivered bytes (same toolchain only)")
    parser.add_argument("--archive", action="store_true",
                        help="write output/review.zip with source, review notes and delivered PDFs")
    options = parser.parse_args()
    check_constant()
    check_example()
    check_projection()
    bilingual()
    delivered()
    if options.build or options.same_pdf:
        for kind in ("paper", "significance"):
            labels, bib = built(kind + "-en")
            assert (labels, bib) == built(kind + "-zh"), kind
            print(f"{kind} matched in both languages, {len(labels)} labels and {len(bib)} references.")
    if options.same_pdf:
        for name in STEMS:
            pdf = name + ".pdf"
            assert (TEX / ".aux" / pdf).read_bytes() == (PDF / pdf).read_bytes(), pdf
        print("All delivered PDFs are identical to the local build.")
    if options.archive:
        review_copy()
