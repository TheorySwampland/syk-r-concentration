"""Check the local source and archived Lean output. Does not invoke Lean.

Run with --emit only when refreshing the source index after checking new
modules. In the default mode a fresh checkout needs only Python, not the
original Lake cache. This is an integrity and reporting utility, never a
substitute for the elaborator or the kernel.
"""
from collections import Counter
from hashlib import sha256
import re
import sys

from interface import check as check_interface
from ledger import closure, group, imports, out, receipts, root, sources, status, texts

archive = root / 'work' / 'audit'
allowed = {'propext', 'Classical.choice', 'Quot.sound'}
publish = sys.argv[1:] == ['--emit']
files = [key for key, path in sources.items() if path.is_relative_to(out)]


def digest(data):
    return sha256(data).hexdigest()


def lean_code(text):
    """Exclude comments and string literals for a conservative lexical check."""
    depth = 0
    in_string = False
    clean = []
    for line in text.splitlines():
        row = ''
        i = 0
        while i < len(line):
            pair = line[i:i + 2]
            if in_string:
                if line[i] == '"':
                    in_string = False
                i += 2 if line[i] == '\\' else 1
            elif depth:
                if pair in {'/-', '-/'}:
                    depth += 1 if pair == '/-' else -1
                    i += 2
                else:
                    i += 1
            elif pair == '--':
                break
            elif pair == '/-':
                depth = 1
                row += ' '
                i += 2
            elif line[i] == '"':
                in_string = True
                i += 1
            else:
                row += line[i]
                i += 1
        if row.strip():
            clean.append(row)
    assert depth == 0 and not in_string
    return clean


def snapshot(path, rows):
    data = ''.join('\t'.join(map(str, row)) + '\n' for row in rows)
    if publish:
        path.write_text(data)
    else:
        assert path.read_text() == data, f'Snapshot mismatch: {path}'


def verify_inputs():
    for base in [root / 'input', out]:
        for line in (base / 'SHA256SUMS').read_text().splitlines():
            sha, src = line.split(maxsplit=1)
            assert digest((base / src).read_bytes()) == sha, src
    for line in (root / 'draft/Tilt/SHA256SUMS').read_text().splitlines():
        sha, src = line.split(maxsplit=1)
        assert digest((root / src).read_bytes()) == sha, src
    for src, dest in [
        ('SYK.lean', 'ResearchAtlas/Foundation/SYK.lean'),
        ('Definition.lean', 'ResearchAtlas/Atlas0063SykStrongSubsystemEth/Definition.lean'),
        ('lean-toolchain', 'lean-toolchain')
    ]:
        assert (root / 'input/atlas' / src).read_bytes() == (out / dest).read_bytes(), dest


def verify_queries(key):
    p = sources[key]
    report = archive / (p.stem + '.txt')
    data = report.read_text()
    source_lines = texts[key].splitlines()
    assert 'SHA-256  ' + digest(p.read_bytes()) in data, key
    assert 'Status   Target built' in data, key
    m = re.search(r'^Log +(.+)$', data, re.M)
    assert m
    log = m.group(1)
    raw = (out / '.lake' / log).read_bytes() if publish else None
    if key == 'SYK.DeliveryAudit':
        original = (archive / 'Delivery.log').read_bytes()
        if publish:
            assert raw == original
        raw = original
    if raw is not None:
        assert (b'error: build failed' in raw) == ('other targets failed' in data)
        assert re.search(r'(Built|Replayed) ' + re.escape(key) + r'\b', raw.decode())
    cmds = {i: line for i, line in enumerate(source_lines, 1)
            if line.startswith(('#check ', '#print axioms '))}
    infos = list(re.finditer(r'^info: SYK/(\w+\.lean):(\d+):0: ', data, re.M))
    assert len(infos) == len(cmds), (key, len(infos), len(cmds))
    names = []
    for j, info in enumerate(infos):
        assert info.group(1) == p.name
        line = int(info.group(2))
        command = cmds.pop(line)
        expected = command.split()[-1].lstrip('@')
        block = data[info.end():infos[j + 1].start() if j + 1 < len(infos) else len(data)].strip()
        if raw is not None:
            assert (info.group() + block).encode() in raw, (key, line)
        if command.startswith('#check '):
            seen = block.split(' :', 1)[0].split('.{', 1)[0].lstrip('@')
            assert seen.split('.')[-1] == expected.split('.')[-1], (line, command, block)
        else:
            record = re.fullmatch(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", block)
            assert record, (command, block)
            name = record.group(1)
            assert name == expected or name.endswith('.' + expected), (command, name)
            used = {part.strip() for part in re.sub(r'\.\{[^}]*\}', '', record.group(2)).split(',')}
            assert used <= allowed, (command, used)
            names.append((name, p.stem, line, ', '.join(sorted(used))))
    assert not cmds
    return len(infos) - len(names), names, log, digest(raw) if raw else None


def main():
    if not __debug__:
        raise RuntimeError('This check requires Python assertions')
    verify_inputs()
    check_interface()
    receipt = archive / 'Receipt.tsv'
    hashes = {} if publish else {
        line.split('\t')[1]: line.split('\t')[2] for line in receipt.read_text().splitlines()[1:]
    }
    reports = [('module', 'log', 'log-sha256', 'transcript-sha256', 'checks', 'axioms')]
    coverage = set(closure(['SYK']))
    assert coverage == {k for k in files if group(k) != 'query'}
    actual = {p for p in out.rglob('*.lean') if '.lake' not in p.parts}
    assert actual == {sources[k] for k in files}
    build = (archive / 'Delivery.log').read_text()
    assert 'Build completed successfully' in build and 'error: ' not in build
    assert 'Built SYK.DeliveryAudit' in build
    tally, sizes, core = Counter(), Counter(), Counter()
    rows = [('module', 'group', 'lines', 'nonblank-code', 'sha256', 'local-imports')]
    proofs = []
    checks, outputs = 0, 0
    for k in sorted(files):
        source = sources[k]
        code = lean_code(texts[k])
        blocked = re.search(r'\b(?:axiom|axioms|admit|sorry|sorryAx|native_decide|unsafe|implemented_by|run_tac|run_cmd)\b|\bimport .*Challenge', '\n'.join(
            line for line in code if not line.startswith('#print axioms ')))
        assert not blocked, (k, blocked.group(0) if blocked else None)
        grp = group(k)
        tally[grp] += 1
        size = len(texts[k].splitlines())
        sizes[grp] += size
        core[grp] += len(code)
        rows.append((k, grp, size, len(code), digest(source.read_bytes()), ' '.join(imports[k]) or '-'))
        if publish:
            assert status(k) == 'object', (k, status(k))
            if k in coverage:
                assert k in receipts(), k
        if grp == 'query':
            c, names, log, log_hash = verify_queries(k)
            if not publish:
                if log_hash is not None:
                    assert log_hash == hashes[log]
                log_hash = hashes[log]
            transcript_hash = digest((archive / (source.stem + '.txt')).read_bytes())
            reports.append((k, log, log_hash, transcript_hash, c, len(names)))
            checks += c
            outputs += 1
            proofs.extend(names)
    snapshot(receipt, reports)
    snapshot(archive / 'Module.tsv', rows)
    snapshot(archive / 'Axiom.tsv', [('name', 'module', 'line', 'axioms'), *sorted(proofs)])
    print('All checks passed for', len(files), 'Lean files including', len(coverage), 'public dependencies and root')
    print('Group, files, lines, lines excluding blanks and comments')
    for grp in sorted(tally):
        print(grp, tally[grp], sizes[grp], core[grp])
    print('Total', sum(tally.values()), sum(sizes.values()), sum(core.values()))
    print(outputs, 'reports,', checks, 'signatures,', len(proofs), 'axiom reports for',
          len({x[0] for x in proofs}), 'distinct names')


if __name__ == '__main__':
    main()
