import networkx as nx

input = [ l.strip() for l in open(0) ]

g = nx.Graph()

grid = set()
for line in input:
    l, r = line.split('-')
    for n in r.split(','):
        g.add_node(l)
        g.add_node(n)
        g.add_edge(l, n)

def part1():
    print(nx.center(g))

def part2():
    with open('gr.dot', 'wt') as f:
        print("""\
graph G {
1 [color="#0000ff",style=filled];
2 [color="#0000ff",style=filled];
3 [color="#0000ff",style=filled];
2026 [color="#ff0000",style=filled];
        """, file=f)
        for v, w in g.edges():
            print(f'{v}--{w};', file=f)
        print('}', file=f)

part1()
part2()