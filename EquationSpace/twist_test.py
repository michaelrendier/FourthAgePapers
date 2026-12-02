#!/usr/bin/env python3
"""twist_test.py -- the author's reading of the network picture (2026-12-02, `archimedes_equation_network-clarification.svg`): the four equatorial clusters e7 (upper left), e2 (right), e3 (lower right), e6 (left)
joined as a FLAT square (yellow: e7-e2, e2-e3, e3-e6, e6-e7) or as a TWISTED one (red: e6-e2, e2-e3, e3-e7, e7-e6, i.e. the two diagonals plus two sides, crossing at the centre); the three STRUTS of the octahedron
are the two equatorial diagonals e6-e2, e7-e3 and the polar axis e0-(untested).  Not registered before the run (the picture arrived after the ledger).
Tests (null: 2,000 shuffles of the address labels over the rows):
 T1 mean inter-cluster density of the twisted cycle vs the flat cycle;   T2 mean density of the three struts vs the other twelve pairs;
 T3 CIRCULATION of the directed definition edges (A uses B: A -> B) around the flat cycle e7->e2->e3->e6->e7 and around the twisted one e6->e2->e3->e7->e6: net (forward - backward) / edges among the four clusters."""
import itertools, json, random
from collections import defaultdict
from pathlib import Path
import numpy as np
random.seed(20261202)
HERE = Path(__file__).resolve().parent
G = json.loads((HERE / "ledger" / "equation_graph.json").read_text())
addr0 = {n["id"]: (n["address"] if n["address"] is not None else 9) for n in G["nodes"]}; ids = list(addr0); vals0 = [addr0[v] for v in ids]
E = G["definition_edges"]; CL = [0, 2, 3, 6, 7, 9]
FLAT = [(7, 2), (2, 3), (3, 6), (6, 7)]; TWIST = [(6, 2), (2, 3), (3, 7), (7, 6)]; STRUTS = [(6, 2), (7, 3), (0, 9)]
CYC_FLAT = [7, 2, 3, 6]; CYC_TWIST = [6, 2, 3, 7]


def stats(amap):
    size = defaultdict(int)
    for a in amap.values(): size[a] += 1
    f = defaultdict(int)
    for a, b in E:
        x, y = amap[a], amap[b]
        if x != y and x in CL and y in CL: f[(x, y)] += 1
    dens = lambda p: (f[(p[0], p[1])] + f[(p[1], p[0])]) / (size[p[0]] * size[p[1]] + 1e-12)
    pairs = list(itertools.combinations(sorted(CL), 2)); key = lambda p: tuple(sorted(p))
    d = {key(p): dens(p) for p in pairs}
    flat = np.mean([d[key(p)] for p in FLAT]); twist = np.mean([d[key(p)] for p in TWIST]); st = np.mean([d[key(p)] for p in STRUTS])
    others = np.mean([d[p] for p in d if p not in {key(s) for s in STRUTS}])
    tot = sum(f[(x, y)] for x in [2, 3, 6, 7] for y in [2, 3, 6, 7] if x != y) or 1
    circ = lambda cyc: sum(f[(cyc[i], cyc[(i + 1) % 4])] - f[(cyc[(i + 1) % 4], cyc[i])] for i in range(4)) / tot
    return d, twist / flat, st / others, circ(CYC_FLAT), circ(CYC_TWIST), tot


d, r_tf, r_so, c_flat, c_twist, tot = stats(addr0)
null = []
for _ in range(2000):
    p = vals0[:]; random.shuffle(p); null.append(stats(dict(zip(ids, p)))[1:5])
null = np.array(null); obs = np.array([r_tf, r_so, c_flat, c_twist])
print("edges among the four equatorial clusters (e2 e3 e6 e7), directed:", tot)
print(f"T1 twisted/flat mean density: {r_tf:.3f}   null {null[:,0].mean():.3f} ± {null[:,0].std():.3f}   p(two-sided) = {(abs(null[:,0]-null[:,0].mean())>=abs(r_tf-null[:,0].mean())).mean():.3f}")
print(f"T2 struts/other twelve pairs: {r_so:.3f}   null {null[:,1].mean():.3f} ± {null[:,1].std():.3f}   p(null >= obs) = {(null[:,1]>=r_so).mean():.3f}")
for name, k, c in (("flat e7->e2->e3->e6", 2, c_flat), ("twisted e6->e2->e3->e7", 3, c_twist)):
    print(f"T3 circulation {name}: {c:+.4f}   null {null[:,k].mean():+.4f} ± {null[:,k].std():.4f}   z = {(c-null[:,k].mean())/(null[:,k].std()+1e-12):+.2f}   p(|null| >= |obs|) = {(abs(null[:,k])>=abs(c)).mean():.3f}")
print("pair densities (x1000):", {f"{a}-{b}": round(1000 * v, 2) for (a, b), v in sorted(d.items())})
