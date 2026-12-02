#!/usr/bin/env python3
"""zeros25k_refine.py -- refinement of the s0 scan of zeros25k_scan.py near its minimum: K = 25,000 zeros, s0 from 0.480 to 0.520 in steps of 0.001, same x values and same formula.
Why: the 0.005-step scan's quadratic fit over [0.40, 0.60] gave 0.4795 for every K; RMS²(s0) is not a parabola (the response grows like x^(2 s0)), so that fit is biased.  The grid minimum is the measurement; here the grid is 5x finer and the fit is local (±0.005)."""
import json, math
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
ZF = ROOT / "RiemannHypothesisProof" / "data" / "zeros_25000_hp.tsv"
gam = np.array([float(l.split("\t")[1]) for l in ZF.read_text().splitlines()[1:]])
LIM = 4000; sv = np.ones(LIM + 1, bool); sv[:2] = False
for i in range(2, int(LIM ** .5) + 1):
    if sv[i]: sv[i * i::i] = False
lam = np.zeros(LIM + 1)
for pr in np.nonzero(sv)[0]:
    q = int(pr)
    while q <= LIM: lam[q] += math.log(pr); q *= int(pr)
psi = np.cumsum(lam)
XS = np.arange(60.5, 3400.5, 1.0); resid = psi[np.floor(XS).astype(int)] - (XS - math.log(2 * math.pi) - 0.5 * np.log(1 - XS ** -2.0))
S0 = np.round(np.arange(0.480, 0.5201, 0.001), 4); C = np.zeros((len(S0), len(XS)))
for a in range(0, len(XS), 100):
    ph = np.outer(np.log(XS[a:a + 100]), gam); cs, sn = np.cos(ph), np.sin(ph)
    for j, s0 in enumerate(S0):
        den = s0 * s0 + gam ** 2; C[j, a:a + 100] = XS[a:a + 100] ** s0 * (cs @ (s0 / den) + sn @ (gam / den))
rms = np.sqrt(np.mean((resid + 2 * C) ** 2, axis=1))
lines = ["s0       RMS (K = 25,000)"] + [f"{s:.3f}    {r:.5f}" for s, r in zip(S0, rms)]
m = (abs(S0 - 0.5) <= 0.005); c2, c1, c0 = np.polyfit(S0[m], rms[m] ** 2, 2); arg = -c1 / (2 * c2)
lines += [f"grid minimum: s0 = {S0[int(np.argmin(rms))]:.3f}  RMS = {rms.min():.5f}", f"local quadratic fit of RMS² on s0 in [0.495, 0.505]: argmin s0 = {arg:.5f}  (curvature {c2:.0f})"]
print("\n".join(lines)); (HERE / "output_zeros25k_refine.txt").write_text("\n".join(lines) + "\n")
json.dump(dict(grid_argmin=float(S0[int(np.argmin(rms))]), local_fit_argmin=float(arg), rms_min=float(rms.min())), open(HERE / "zeros25k_refine.json", "w"))
