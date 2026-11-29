"""Exact colored incidence-graph isomorphisms with individualized site/label vertices."""
import itertools
from collections import Counter, defaultdict
from functools import lru_cache


class Incidence:
    def __init__(self,parents,rows,target,goal):
        n = len(rows)
        internal = sorted(set(parents[1:]))
        targets = dict(zip(internal,target or []))
        colors = [("root" if v==0 else "site",targets.get(v,0)) for v in range(n)]
        colors += [("label",0)]*7
        self.base = tuple(sorted(set(colors)).index(c) for c in colors)
        self.links = [[] for _ in colors]
        for v in range(1,n):
            self.links[v].append((1,parents[v]))
            self.links[parents[v]].append((2,v))
        for v in range(n):
            for j in range(7):
                a = bool(rows[v] & (1<<j))
                b = bool(goal and goal[v] & (1<<j))
                if a or b:
                    typ = 3 + int(a) + 2*int(b)
                    self.links[v].append((typ,n+j))
                    self.links[n+j].append((typ,v))
        self.nsites = n
        self.stable = self.refine(self.base,self.base)[0]

    def refine(self,left,right):
        while True:
            old_classes = len(set(left))
            table = {}
            def advance(colors):
                result = []
                for v,neighborhood in enumerate(self.links):
                    key = (colors[v],tuple(sorted((rel,colors[w]) for rel,w in neighborhood)))
                    result.append(table.setdefault(key,len(table)))
                return tuple(result)
            left,right = advance(left),advance(right)
            if Counter(left) != Counter(right):
                return None
            if len(table) == old_classes:
                return left,right

    def search(self,left,right):
        pair = self.refine(left,right)
        if pair is None:
            return False
        left,right = pair
        sizes = Counter(left)
        cells = [(n,c) for c,n in sizes.items() if n>1]
        if not cells:
            # Confirm every typed adjacency under the unique remaining bijection.
            mapping = [right.index(c) for c in left]
            return all(sorted((rel,mapping[w]) for rel,w in links) == sorted(self.links[mapping[v]])
                       for v,links in enumerate(self.links))
        _,c = min(cells)
        v = left.index(c)
        mark = max(left)+1
        l = list(left);l[v] = mark
        for w,color in enumerate(right):
            if color == c:
                r = list(right);r[w] = mark
                if self.search(tuple(l),tuple(r)):
                    return True
        return False

    @lru_cache(maxsize=8192)
    def admits(self,fixed):
        left,right = list(self.stable),list(self.stable)
        if len({v for v,w in fixed}) != len(fixed) or len({w for v,w in fixed}) != len(fixed):
            return False
        for c,(v,w) in enumerate(fixed,max(left)+1):
            if self.stable[v] != self.stable[w]:
                return False
            left[v]=right[w]=c
        return self.search(tuple(left),tuple(right))

    def order(self):
        fixed = []
        total = 1
        for v,col in enumerate(self.stable):
            points = [(u,u) for u in fixed]
            candidates = [w for w in range(v,len(self.stable)) if self.stable[w]==col]
            orbit = sum(self.admits(tuple(points+[(v,w)])) for w in candidates)
            assert orbit>=1
            total *= orbit
            fixed.append(v)
        return total

    def verify(self,report,candidates):
        n = self.nsites
        assert report["order"] == self.order()
        groups = defaultdict(list)
        for j,col in enumerate(self.stable[n:]):
            groups[col].append(j)
        label_images = []
        for blocks in itertools.product(*(itertools.permutations(group) for group in groups.values())):
            perm = list(range(7))
            for domain,block in zip(groups.values(),blocks):
                for src,dest in zip(domain,block):
                    perm[src]=dest
            if self.admits(tuple((n+j,n+k) for j,k in enumerate(perm))):
                label_images.append(perm)
        assert sorted(label_images) == report["label_permutations"]
        assert report["site_kernel"] * len(label_images) == report["order"]
        remaining = set(candidates)
        orbits = []
        while remaining:
            code = min(remaining)
            v,j = divmod(code,7)
            # Test all 168 possible images, including candidates outside the supplied set.
            orbit = [7*w+k for w in range(n) for k in range(7)
                     if self.admits(((v,w),(n+j,n+k)))]
            assert set(orbit)<=remaining
            remaining.difference_update(orbit)
            orbits.append(orbit)
        assert report["orbits"] == orbits and report["fixed"] == [g[0] for g in orbits if len(g)==1]
