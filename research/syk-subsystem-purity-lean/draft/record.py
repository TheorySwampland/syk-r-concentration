"""Extract complete declaration blocks from existing local Lean build diagnostics.

This performs no compilation. A failure in a separate target is not hidden by
aggregating return codes. Each saved report identifies the original log.
"""
from pathlib import Path
from hashlib import sha256
import re
import sys

root = Path(__file__).resolve().parents[1]
output = root / 'output'
lake = output / '.lake'
destination = root / 'work' / 'audit'
destination.mkdir(parents=True, exist_ok=True)
accepted = {'propext', 'Classical.choice', 'Quot.sound'}


def extract(module):
    src = output / f'SYK/{module}.lean'
    names = re.findall(r'^#print axioms (\S+)', src.read_text(), flags=re.M)
    if not names:
        raise ValueError('No axiom check ' + module)
    expected = re.findall(r'^#check\s+@?(\S+)', src.read_text(), flags=re.M)
    ole = lake / f'build/lib/lean/SYK/{module}.olean'
    if not ole.exists() or src.stat().st_mtime_ns > ole.stat().st_mtime_ns:
        print(module, 'source changed after last build or no object file')
        return
    for log in sorted(lake.glob('*.log'), key=lambda p: p.stat().st_mtime_ns, reverse=True):
        content = log.read_text(errors='replace')
        if not re.search(r'(?:Built|Replayed) SYK\.' + module + r'\b', content):
            continue
        msgs = []
        for ln in content.splitlines():
            if ln.startswith(f'info: SYK/{module}.lean:'):
                msgs.append(ln)
            elif (ln.startswith(' ') or ln == '') and msgs:
                msgs[-1] += '\n' + ln
            elif ln.startswith(('trace:', 'warning:', 'error:')):
                if len(msgs) >= len(expected) + len(names):
                    break
        checks = [x for x in msgs if 'depends on axioms:' in x or 'does not depend on any axioms' in x]
        if len(checks) != len(names) or len(msgs) != len(names) + len(expected):
            continue
        for nm, msg in zip(names, checks):
            decl = re.search("'([^']+)' (?:depends|does not depend)", msg)
            if not decl or decl.group(1).split('.')[-1] != nm.split('.')[-1]:
                raise ValueError((nm, msg))
            m = re.search(r'depends on axioms: \[([^\]]*)\]', msg)
            if m:
                used = {item.strip() for item in re.sub(r'\.\{[^}]*\}', '', m.group(1)).split(',')}
                if not used <= accepted:
                    raise ValueError((nm, used))
        summary = ('Source   SYK/' + src.name + '\nSHA-256  ' + sha256(src.read_bytes()).hexdigest()
                   + '\nLog      ' + log.name + '\nStatus   '
                   + ('Target built, other targets failed' if 'error: build failed' in content
                      else 'Target built') + '\n')
        txt = summary + '\n' + '\n'.join(x.rstrip() for x in msgs) + '\n'
        (destination / f'{module}.txt').write_text(txt)
        print(module, len(expected), 'signatures', len(names), 'axiom reports', log.name)
        return
    print(module, 'no matching complete audit log')


if __name__ == '__main__':
    for item in sys.argv[1:]:
        extract(item)
