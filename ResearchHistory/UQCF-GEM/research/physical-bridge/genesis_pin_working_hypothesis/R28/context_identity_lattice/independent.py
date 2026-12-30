from itertools import product, combinations
from hashlib import sha256
R = range(4)
faces = {i: tuple(f for f in R if f != i) for i in R}
parts = [(0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2)]
patterns = list(product(parts, repeat=4))

def invalid(p):
    for choice in product(*(set(row) for row in p)):
        edges = set()
        for f in R:
            present = [i for i in R if i != f and p[i][faces[i].index(f)] == choice[i]]
            edges.update(combinations(present, 2))
        if len(edges) == 6:
            return True
    return False

def cost(p):
    return sum(len(set(row)) for row in p)

def key(p):
    return ':'.join(''.join(map(str,row)) for row in p)

valid = [p for p in patterns if not invalid(p)]
# Independently generate all refinements of each minimum by splitting classes.
mins = [p for p in valid if cost(p) == 6]
def refinements(row):
    return [q for q in parts if all(q[a]!=q[b] or row[a]==row[b] for a,b in combinations(range(3),2))]
constructed = {p for m in mins for p in product(*(refinements(row) for row in m))}
assert constructed == set(valid)
assert len(mins)==16 and len(valid)==510
for k in range(4,13):
    print(k, sum(cost(p)==k for p in patterns), sum(cost(p)==k for p in valid))
print('feasible_key_sha256', sha256(('\n'.join(sorted(map(key,valid)))+'\n').encode()).hexdigest())
