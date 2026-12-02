from collections import Counter
input = [ l.strip() for l in open(0) ]
pattern = 'roygbv'

def part1(line):
    curr = 0
    total = 0
    for c in line:
        new = pattern.find(c, 0)
        dist = new - curr
        if dist <= 0:
            dist += len(pattern)
        curr = new
        total += dist
    print(total)

def part2(line):
    l = len(pattern)
    def find_next(curr, remaining):
        cpos = pattern.find(curr, 0)
        for i in range(l):
            npos = (cpos - i - 1) % l
            next = pattern[npos]
            assert npos >= 0 and npos != cpos and next != curr
            if next in remaining:
                return next, npos - cpos if npos > cpos else l - cpos + npos

    c = dict(Counter(line))
    curr = 'r'
    total = c.get(curr, 0) * len(pattern)
    while True:
        del c[curr]
        if len(c) == 0:
            print(total)
            return
        curr, dist = find_next(curr, c)
        total += dist + (c[curr] - 1) * l

for line in input:
    part1(line)

for line in input:
    part2(line)
