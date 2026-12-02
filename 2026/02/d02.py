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
    def distance_from(curr, other):
        cpos = pattern.find(curr, 0)
        new = pattern.find(other, 0)
        dist = new - cpos
        if dist <= 0:
            dist += len(pattern)
        return dist

    def find_next(curr, remaining):
        d = { c: distance_from(curr, c) for c in remaining }
        l = sorted(d.items(), key=lambda x: -x[1])
        return l[0]

    c = dict(Counter(line))
    curr = 'r'
    total = max(c[curr], 0) * len(pattern)
    while True:
        del c[curr]
        if len(c) == 0:
            print(total)
            return
        curr, dist = find_next(curr, c)
        total += dist + (c[curr] - 1) * len(pattern)


for line in input:
    part1(line)

for line in input:
    part2(line)
