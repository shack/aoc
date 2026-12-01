from collections import Counter
input = [ int(l.strip()) for l in open(0) ]
c = Counter(input)
c = sorted(c, key=lambda a: c[a])
print(c[-1] * c[-2] * c[-3])
print(c[0] * c[1] * c[2])