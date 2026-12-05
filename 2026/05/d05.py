import re
import sys

sys.setrecursionlimit(20000)
input = [ l.strip() for l in open(0) ]

CMDS = re.compile(r'' \
    r'(\[(?P<num>\d+)\])|' \
    r'(\[\*(?P<mul>\d+)\])|' \
    r'(\[/(?P<div>\d+)\])|' \
    r'(\[(?P<sbs>\d->\d)\])|' \
    r'(\[(?P<oct>oct)\])|' \
    r'(\[(?P<bksp>bksp)\])')

def cmd(state, c):
    if m := CMDS.fullmatch(c):
        for k, v in m.groupdict().items():
            if v is not None:
                match k:
                    case 'num':
                        s = str(state)
                        return int(v) if state == 0 else int(str(state) + v)
                    case 'mul':
                        return state * int(v)
                    case 'div':
                        return state // int(v)
                    case 'sbs':
                        s = str(state)
                        a, b = v.split('->')
                        s = s.replace(a, b)
                        return int(s)
                    case 'oct':
                        return int(oct(state)[2:])
                    case 'bksp':
                        s = str(state)
                        return int(str(state)[:-1]) if len(s) > 1 else 0
        assert False, 'no match'
    assert False, 'no cmd'

def sim(cmds, left, state, nums):
    nums.add(state)
    if left > 0:
        for c in cmds:
            s = cmd(state, c)
            sim(cmds, left - 1, s, nums)

def cmd2(state, c):
    s = cmd(state, c)
    return state if len(str(s)) > 4 else s

def sim2(cmds, state, nums):
    nums.add(state)
    for c in cmds:
        s = cmd2(state, c)
        if s != state and not s in nums:
            sim2(cmds, s, nums)

for line in input:
    cmds = line.split(' ')
    res = set()
    sim(cmds, 3, 0, res)
    print(sum(res))
    res.clear()
    sim2(cmds, 0, res)
    print(sum(res))