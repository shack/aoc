from z3 import *
input = [ l.strip() for l in open(0) ]

def check_len(line, l):
    cs = [ ' ' ] * l
    for i, c in enumerate(line):
        idx = i % l
        if c != '?':
            if cs[idx] != ' ' and cs[idx] != c:
                return False
            else:
                cs[idx] = c
    return True

def search(line):
    for l in range(1, len(line) + 1):
        if check_len(line, l):
            return l

def part1():
    sum = 0
    for line in input:
        sum += search(line)
    print(sum)

def part2():
    line = ''.join(input)
    print(search(line))


part1()
part2()