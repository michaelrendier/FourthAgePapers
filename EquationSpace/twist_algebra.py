#!/usr/bin/env python3
"""twist_algebra.py -- flat versus twisted loops through the four equatorial clusters e2, e3, e6, e7, algebraically.
Cayley-Dickson product (a,b)(c,d) = (ac - d* b, da + b c*) on basis units; a loop is a word of four units whose indices XOR to 0 (so its value is a scalar +-1); the five bracketings of four factors are evaluated.
FLAT  = all five bracketings agree.  TWISTED = the sign depends on the bracketing (a half-twist: holonomy -1).  Also the associators of the triples (a Fano line has XOR 0 and associator 0).
Not registered before the run (the author's reading of the picture, 2026-12-02)."""
import itertools
import numpy as np

def conj(v):
    o = -v.copy(); o[0] = v[0]; return o
def mul(x, y):
    if len(x) == 1: return x * y
    h = len(x) // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(8)
e = lambda i: E[i]
def brackets(a, b, c, d):
    return {"((ab)c)d": mul(mul(mul(a, b), c), d), "(a(bc))d": mul(mul(a, mul(b, c)), d), "(ab)(cd)": mul(mul(a, b), mul(c, d)), "a((bc)d)": mul(a, mul(mul(b, c), d)), "a(b(cd))": mul(a, mul(b, mul(c, d)))}
LINES = [{1, 2, 3}, {1, 4, 5}, {1, 6, 7}, {2, 4, 6}, {2, 5, 7}, {3, 4, 7}, {3, 5, 6}]
print("triples among the equatorial clusters {e2, e3, e6, e7}: associator norm; on a Fano line?")
for t in itertools.combinations([2, 3, 6, 7], 3):
    a, b, c = (e(i) for i in t); assoc = mul(mul(a, b), c) - mul(a, mul(b, c))
    print(f"  {t}: XOR = {t[0]^t[1]^t[2]}, associator norm {np.linalg.norm(assoc):.1f}, line: {set(t) in LINES}")
print("\nloops through the four clusters (indices XOR to 0 -> scalar value), by cyclic order; sign under the five bracketings:")
seen = set(); rows = []
for p in itertools.permutations([2, 3, 6, 7]):
    key = min(tuple(p[i:] + p[:i]) for i in range(4)); key = min(key, min(tuple(reversed(key[i:] + key[:i])) for i in range(4)))
    if key in seen: continue
    seen.add(key); vals = brackets(*(e(i) for i in p)); sc = {k: round(float(v[0])) for k, v in vals.items()}
    rows.append((p, sc, len(set(sc.values())) == 1))
for p, sc, flat in rows:
    print(f"  order {p}: {sc}  ->  {'FLAT (bracketing-independent)' if flat else 'TWISTED (sign depends on bracketing)'}")
cyc = {"flat (yellow) e7,e2,e3,e6": (7, 2, 3, 6), "twisted (red) e6,e2,e3,e7": (6, 2, 3, 7)}
print("\nthe author's two cycles:")
for name, p in cyc.items():
    sc = {k: round(float(v[0])) for k, v in brackets(*(e(i) for i in p)).items()}; print(f"  {name}: {sc}  {'FLAT' if len(set(sc.values()))==1 else 'TWISTED'}")

print("\ncontrols (the test can return FLAT): loops inside a Fano line / quaternion triple")
for p in ((1, 2, 1, 2), (2, 4, 2, 4), (1, 2, 3, 0), (3, 5, 3, 5), (2, 3, 2, 3)):
    sc = {k: round(float(v[0])) for k, v in brackets(*(e(i) for i in p)).items()}
    print(f"  {p}: {sc}  {'FLAT' if len(set(sc.values()))==1 else 'TWISTED'}")
