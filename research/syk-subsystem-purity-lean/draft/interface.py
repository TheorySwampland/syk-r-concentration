"""Check the readable theorem headers against the exact public Lean sources.

The public audit records the elaborated types. This check keeps the short
rendering in the manuscript index in sync with the declaration headers.
Run with --fill on a template containing <type ...> placeholders only.
"""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
out = root / 'output/SYK'
guide = root / 'work/Result.md'
public = (out / 'DeliveryAudit.lean').read_text()
names = re.findall(r'^#check @SYK\.(\S+)$', public, re.M)
section_binders = {
    'vacuum_lower': ' {m : ℕ}',
    'syk_selected_tail': ' {m : ℕ}',
    'syk_selected_quantile': ' {m : ℕ}',
    'band_exceedance_iff_selection': ' {m n : ℕ}',
}


def headers():
    assert len(names) == len(set(names)) == 20
    short = {name.split('.')[-1]: name for name in names}
    pattern = re.compile(r'^theorem (' + '|'.join(map(re.escape, short)) +
                         r')(?= |$)(.*?) :=(?: by)?$', re.M | re.S)
    rendered = {}
    for source in sorted(out.glob('*.lean')):
        for match in pattern.finditer(source.read_text()):
            key, body = match.groups()
            name = short[key]
            assert name not in rendered
            rendered[name] = 'theorem ' + name + section_binders.get(key, '') + body
    assert set(rendered) == set(names)
    return rendered


def check(fill=False):
    declarations = headers()
    doc = guide.read_text()
    if fill:
        for k, header in declarations.items():
            token = f'<type {k}>'
            assert doc.count(token) == 1, k
            doc = doc.replace(token, header)
        guide.write_text(doc)
    code = '\n'.join(re.findall(r'^```lean\n(.*?)\n```$', doc, re.M | re.S))
    assert code.count('theorem ') == len(names)
    for key, header in declarations.items():
        assert (code + '\n').count(header + '\n') == 1, key
    print(len(names), 'readable declarations match the checked Lean source headers')


if __name__ == '__main__':
    check(sys.argv[1:] == ['--fill'])
