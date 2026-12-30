"""Independent graph contraction and signal checks. Standard library only."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod


@lru_cache(None)
def contractions(n, es):
    # Test bipartiteness by propagation, then contract each possible edge.
    color = {}
    bad = False
    for v in range(n):
        if v in color:
            continue
        color[v] = 0
        stack = [v]
        while stack:
            a = stack.pop()
            for x,y in es:
                if a not in (x,y):
                    continue
                b = x+y-a
                if b in color:
                    bad |= color[b] == color[a]
                else:
                    color[b] = 1-color[a]
                    stack.append(b)
    if not bad:
        return 0
    choices = []
    for i,j in es:
        move = [i if k == j else k-int(k > j) for k in range(n)]
        new = {tuple(sorted((move[x],move[y]))) for x,y in es if move[x]!=move[y]}
        choices.append(contractions(n-1,tuple(sorted(new))))
    return 1+min(choices)


def forest_min(n, es):
    best = n
    for code in range(1 << (n-1)):
        ids = list(range(n))
        for a,b in es:
            if ((code>>a) ^ (code>>b)) & 1 == 0:
                x,y = ids[a],ids[b]
                ids = [x if z==y else z for z in ids]
        best = min(best,n-len(set(ids)))
    return best


for n in range(1,6):
    pairs = list(combinations(range(n),2))
    for subset in range(1<<len(pairs)):
        es = tuple(e for i,e in enumerate(pairs) if (subset>>i)&1)
        assert forest_min(n,es)==contractions(n,es)
for m in range(1,6):
    es = [e for j in range(1,m+1) for e in combinations((0,2*j-1,2*j),2)]
    assert forest_min(2*m+1,es)==m
for parity,q in product((-1,1),range(3)):
    laws = []
    for k in range(3):
        signals = Counter()
        for s,z in product((-1,1),range(3)):
            for packet in product((-1,1),repeat=3):
                if prod(packet)==parity and packet[k]==s:
                    signals[packet,(z+q*k)%3] += 1
        laws.append(signals)
    assert laws[0]==laws[1]==laws[2]
for a,b,k,z in product(range(3), repeat=4):
    diff = ((z+a*k)%3-(z+b*k)%3)%3
    candidates = [j for j in range(3) if (a-b)*j%3==diff]
    assert candidates==([k] if a!=b else [0,1,2])
print("All 1,099 labeled graphs on one to five vertices, five windmills and ternary keys passed.")
