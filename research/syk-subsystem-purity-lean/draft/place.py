"""Move a named group of this unit's Lean files without compiling.

Use 'place.py prepare <target>' to move its outstanding imports from draft
into the local build tree. 'place.py shelve ...' sets aside unverified files.
The latter takes individual module names and does not follow imports.
"""
from pathlib import Path
from sys import argv
import ledger


def move(key, mode):
    src = ledger.sources[key]
    package_path = Path(*key.split('.')).with_suffix('.lean')
    if mode == 'prepare':
        dest = ledger.out / package_path
    else:
        if not src.is_relative_to(ledger.out):
            return
        dest = ledger.root / 'draft/Pending' / package_path
    if src == dest:
        return
    if dest.exists():
        raise RuntimeError('Duplicate destination: ' + str(dest))
    dest.parent.mkdir(exist_ok=True, parents=True)
    src.rename(dest)
    for doc in (ledger.root / 'work').glob('*.md'):
        old = doc.read_text()
        new = old.replace('](../' + str(src.relative_to(ledger.root)) + ')',
                          '](../' + str(dest.relative_to(ledger.root)) + ')')
        if old != new:
            doc.write_text(new)
    print(key)


if __name__ == '__main__':
    if len(argv) < 3 or argv[1] not in ['prepare', 'shelve']:
        raise SystemExit(__doc__)
    keys = [item if item in ledger.sources else 'SYK.' + item for item in argv[2:]]
    if argv[1] == 'prepare':
        keys = ledger.closure(keys)
    for key in keys:
        move(key, argv[1])
