import re
from z3 import *

input = [ l.strip() for l in open(0) ]

pat = re.compile(r'' \
    r'((?P<who1>\w+) is at (?P<x1>\d+),(?P<y1>\d+))|' \
    r'((?P<who2>\w+) is (?P<x2>[+-]\d+),(?P<y2>[+-]\d+) from (?P<whom>\w+))|' \
    r'((?P<who3>\w+) is between (?P<a>\w+) and (?P<b>\w+))')

def vs(name):
    return Real(f'x{name}'), Real(f'y{name}')

def process(line, s):
    m = pat.fullmatch(line)
    assert m, 'no cmd'
    d = m.groupdict()
    if n := d['who1']:
        x, y = vs(n)
        s.add(x == int(d['x1']))
        s.add(y == int(d['y1']))
    elif n := d['who2']:
        b = d['whom']
        xa, ya = vs(n)
        xb, yb = vs(b)
        s.add(xa == xb + int(d['x2']))
        s.add(ya == yb + int(d['y2']))
    else:
        assert 'who3' in d
        a, b, n = d['a'], d['b'], d['who3']
        xa, ya = vs(a)
        xb, yb = vs(b)
        xn, yn = vs(n)
        s.add(xn == (xa + xb) / 2)
        s.add(yn == (ya + yb) / 2)

s = Solver()
for line in input:
    process(line, s)

assert s.check() == sat
m = s.model()
for n in ['SHOVEL', 'X']:
    x, y = vs(n)
    print(f'{m[x]},{m[y]}')