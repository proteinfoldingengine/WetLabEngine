"""Python 3.10+. Enumerate the fixed-state restricted 4 by 4 star."""
from itertools import permutations, product
from collections import Counter

# A pair hits all rows iff some two labels suffice. Four always suffice.
pairs = [3, 5, 6, 9, 10, 12]
states = {s for s in product(range(1,16), repeat=4)
          if all(any(not (r & h) for r in s) for h in pairs)}
P = list(permutations(range(4)))
G = [(p, [sum(1 << q[j] for j in range(4) if x >> j & 1)
          for x in range(16)]) for p in P for q in P]

def act(g, s):
    p, table = g
    return tuple(table[s[i]] for i in p)

def edits(s):
    for i, j in product(range(4), repeat=2):
        t = s[:i] + (s[i] ^ (1 << j),) + s[i+1:]
        if t in states:
            yield t

fixed, reversible, orbits = {}, {}, []
left = states.copy()
while left:
    x = min(left)
    orbit = {act(g,x) for g in G}
    left -= orbit
    orbits.append(orbit)
    H = [g for g in G if act(g,x) == x]
    F = [t for t in edits(x) if all(act(g,t) == t for g in H)]
    R = [t for t in F if sum(act(g,t)==t for g in G) == len(H)]
    for g in G:
        s = act(g,x)
        fixed[s] = {act(g,t) for t in F}
        reversible[s] = {act(g,t) for t in R}

U = {s:next(iter(T)) for s,T in fixed.items() if len(T)==1}
D = {s:t for s,t in U.items() if U.get(t)==s}
family = {}
for q in P:
    for i in range(4):
        x = [1 << j for j in q[:3]]
        x.insert(i, 15 ^ (1 << q[3]))
        y = x.copy()
        y[i] = 15
        family[tuple(x)] = tuple(y)
        family[tuple(y)] = tuple(x)
if D != family or len(D)!=192 or len(states)!=2976:
    raise ValueError("family mismatch")
print("states, directed edges, orbits",len(states),sum(1 for s in states for t in edits(s)),len(orbits))
for table in [fixed,reversible]:
    print("degree:frequency", sorted(Counter(map(len,table.values())).items()))
print("unique fixed, mutually unique, pairs",len(U),len(D),len(D)//2)
print("unique reversible only criterion",sum(len(t)==1 for t in reversible.values()))
# All equivariant maps D -> D from possible images of two representatives.
reps = [min(O) for O in orbits if min(O) in D]
def images(x):
    H = [g for g in G if act(g,x)==x]
    for y in D:
        if all(act(g,y)==y for g in H):
            yield {act(g,x):act(g,y) for g in G}
counts = Counter()
for parts in product(*(images(x) for x in reps)):
    M = {s:t for part in parts for s,t in part.items()}
    counts[len(set(M.values())),sum(s!=t for s,t in M.items())] += 1
print("(image size, moved):frequency",sorted(counts.items()))
if counts != Counter({(192,0):1,(192,192):1,(96,96):2}):
    raise ValueError("map classification mismatch")
