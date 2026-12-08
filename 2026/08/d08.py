import math

input  = [ l.strip() for l in open(0) ]
seed   = input[0].split(' ')[1]
start  = int(input[1].split(' ')[2])
length = int(input[2].split(' ')[2])

def inv(n):
    return

def char_at(n):
    if n > len(seed):
        n -= len(seed)
        i = math.ceil((math.sqrt(8 * n + 1) - 1) / 2)
        t = i * (i + 1) // 2
        return char_at(t - n + i)
    else:
        return seed[n - 1]

def res(s, l):
    return ''.join(char_at(i) for i in range(s, s + l))

print(res(start, length))
print(res(start + 100000000000000, length))