"""Inspect the local Lean dependency graph and report conservative source counts.

No Lean command is executed. This is for locating stale files, not certification.
With module names, print their missing or modified local dependencies in order.
Without arguments, count all source files, including imported third-party files.
"""
from collections import Counter
from functools import cache
from hashlib import sha256
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
out = root / 'output'
lake = out / '.lake' / 'build' / 'lib' / 'lean'
sources = {}
for pkg in ['SYK', 'TauCeti', 'ResearchAtlas', 'PaperLib']:
    for file in sorted((out / pkg).rglob('*.lean')):
        sources['.'.join(file.relative_to(out).with_suffix('').parts)] = file
sources['SYK'] = out / 'SYK.lean'
for pattern in ['*/TauCeti/**/*.lean', '*/SYK/*.lean', 'Rotation/*.lean',
                'Parseval*.lean', 'Moment/*.lean', 'MajoranaOverlap.lean']:
    for file in sorted((root / 'draft').glob(pattern)):
        if 'TauCeti' in file.parts:
            key = '.'.join(file.relative_to(root / 'draft').with_suffix('').parts[1:])
        else:
            key = 'SYK.' + file.stem
        if key in sources:
            raise ValueError('Duplicate ' + key)
        sources[key] = file
texts = {k: p.read_text() for k, p in sources.items()}
imports = {k: re.findall(
    r'^(?:public )?import (?:all )?((?:SYK|TauCeti|ResearchAtlas|PaperLib)\.[\w.]+)', text, re.M)
    for k, text in texts.items()}


def closure(keys):
    found, active, order = set(), set(), []
    def visit(k):
        if k in found:
            return
        if k in active:
            raise ValueError('Cycle near ' + k)
        active.add(k)
        for dep in imports[k]:
            visit(dep)
        active.remove(k)
        found.add(k)
        order.append(k)
    for name in keys:
        visit(name)
    return order


@cache
def status(k):
    p = sources[k]
    if not p.is_relative_to(out):
        return 'draft'
    obj = lake / p.relative_to(out).with_suffix('.olean')
    if not obj.is_file():
        return 'no-object'
    if p.stat().st_mtime_ns > obj.stat().st_mtime_ns:
        return 'modified'
    if any(status(dep) != 'object' for dep in imports[k]):
        return 'check-dependency'
    return 'object'


def group(k):
    if k == 'SYK':
        return 'index'
    if k.startswith('ResearchAtlas.'):
        return 'Atlas'
    if not k.startswith('SYK.') or k in ['SYK.SpectrumWeyl', 'SYK.MomentTilted']:
        return 'upstream'
    if 'Audit' in k:
        return 'query'
    if k in ['SYK.Sphere', 'SYK.SphereBeta', 'SYK.Spectrum', 'SYK.RotationWeight', 'SYK.TiltRotation']:
        return 'adaptation'
    return 'local'


def main():
    args = sys.argv[1:]
    all_files = closure(sources)
    if args == ['--manifest']:
        print('module\tgroup\tlines\tSHA-256')
        for k in sorted(sources):
            if sources[k].is_relative_to(out):
                print(k, group(k), len(texts[k].splitlines()),
                      sha256(sources[k].read_bytes()).hexdigest(), sep='\t')
        return
    if args:
        for arg in args:
            deps = closure([arg if arg in sources else 'SYK.' + arg])
            todo = [k for k in deps if status(k) != 'object']
            print(arg, len(deps), 'modules, pending', len(todo),
                  '(%d lines)' % sum(len(texts[k].splitlines()) for k in todo))
            print(' '.join(k.removeprefix('SYK.') for k in todo))
        return
    count, lines = Counter(), Counter()
    for k in all_files:
        key = status(k), group(k)
        count[key] += 1
        lines[key] += len(texts[k].splitlines())
    for key in sorted(count):
        print('%-18s %-11s %3d %6d' % (*key, count[key], lines[key]))
    print('Total', len(all_files), 'files', sum(lines.values()), 'lines')


if __name__ == '__main__':
    main()
