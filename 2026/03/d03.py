input = [ l.strip() for l in open(0) ]

w = len(input[0])
h = len(input)
assert w == h

def part1():
    cnt = 0
    for x in range(w):
        for y in range(h):
            for z in range(1, w):
                if x + z >= w or y + z >= w:
                    continue
                ox, oy = x + z, y + z
                cnt += input[y][x] == '#' and input[oy][x] == '#' and input[oy][ox] == '#' and input[y][ox] == '#'
    print(cnt)

def part2():
    cnt = 0
    for x in range(w):
        for y in range(h):
            for z in range(1, w):
                for dx in range(0, z):
                    dy = z - dx
                    l = [ (y, x), (y + dy, x + dx), (y + dx + dy, x + dx - dy), (y + dx, x - dy) ]
                    if any(x >= w or y >= w or x < 0 or y < 0 for (y, x) in l):
                        continue
                    cnt += all (input[y][x] == '#' for y, x in l)
    print(cnt)

part1()
part2()