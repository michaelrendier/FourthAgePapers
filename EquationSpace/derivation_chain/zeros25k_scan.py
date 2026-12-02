#!/usr/bin/env python3
"""zeros25k_scan.py -- the "primes at 1/2" measurement on the 25,000 zeros in RiemannHypothesisProof (Cody 2026-12-02: "redo that pdf with the 25000 already constructed zeros ... you're missing something by going so small").
Inputs: RiemannHypothesisProof/data/zeros_25000_hp.tsv (gamma_1 ... gamma_25000, 32 digits, T = 21942.59; recreated in-house by experiments/zeros25k_rerun.py, stage A);  true psi(x) = sum_{p^k <= x} ln p from a sieve.
Explicit formula (cited: Davenport ch. 17):  psi(x) = x - 2 Re sum_n x^rho_n/rho_n - ln 2pi - (1/2) ln(1 - x^-2),   rho_n = s0 + i gamma_n   (s0 is SCANNED; the target 1/2 is not an input).
Because x^(s0 + i t)/(s0 + i t) = x^s0 (cos(t ln x) + i sin(t ln x)) (s0 - i t)/(s0^2 + t^2), the matrices cos(t ln x), sin(t ln x) are computed once and every s0 is two matrix-vector products.
Outputs: zeros25k_scan.json, output_zeros25k_scan.txt."""
import hashlib, json, math, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
ZF = ROOT / "RiemannHypothesisProof" / "data" / "zeros_25000_hp.tsv"
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
t0 = time.time()
sha = hashlib.sha256(ZF.read_bytes()).hexdigest()
gam = np.array([float(l.split("\t")[1]) for l in ZF.read_text().splitlines()[1:]])
say(f"zero file: {ZF.relative_to(ROOT)}  rows {len(gam)}  first {gam[0]:.12f}  last {gam[-1]:.9f}  sha256 {sha}")
LIM = 1_500_000
sv = np.ones(LIM + 1, bool); sv[:2] = False
for i in range(2, int(LIM ** .5) + 1):
    if sv[i]: sv[i * i::i] = False
lam = np.zeros(LIM + 1)
for pr in np.nonzero(sv)[0]:
    q = int(pr)
    while q <= LIM: lam[q] += math.log(pr); q *= int(pr)
psi = np.cumsum(lam)
XS = np.arange(60.5, 3400.5, 1.0); true = psi[np.floor(XS).astype(int)]
smooth = XS - math.log(2 * math.pi) - 0.5 * np.log(1 - XS ** -2.0)
resid = true - smooth                                            # = -2 Re sum x^rho / rho
KS = [150, 1000, 5000, 25000]; S0 = np.round(np.arange(0.30, 0.7001, 0.005), 4)
def build(gam_):
    """per K: sums over zeros of cos(t ln x)/(s0^2+t^2), t sin(t ln x)/(s0^2+t^2), for every s0"""
    C = {K: np.zeros((len(S0), len(XS))) for K in KS}
    for a in range(0, len(XS), 100):
        lx = np.log(XS[a:a + 100]); ph = np.outer(lx, gam_)         # (100, 25000)
        cs, sn = np.cos(ph), np.sin(ph)
        for j, s0 in enumerate(S0):
            den = s0 * s0 + gam_ ** 2
            a1 = cs @ (s0 / den); a2 = sn @ (gam_ / den)           # all K at once is cumulative: do per K
            for K in KS:
                C[K][j, a:a + 100] = XS[a:a + 100] ** s0 * ((cs[:, :K] @ (s0 / den[:K])) + (sn[:, :K] @ (gam_[:K] / den[:K])))
    return C
C = build(gam)
res = {}
say("\nRMS of psi_true − psi_formula over %d values of x in [60.5, 3400.5], zeros placed at Re = s0 (K = number of zeros used)" % len(XS))
say("  s0      " + "  ".join(f"K={K:>6d}" for K in KS))
rms = {K: np.sqrt(np.mean((resid + 2 * C[K]) ** 2, axis=1)) for K in KS}
for j, s0 in enumerate(S0):
    if abs(round(s0 * 100) - s0 * 100) < 1e-9 and int(round(s0 * 100)) % 5 == 0:
        say(f"  {s0:5.3f}  " + "  ".join(f"{rms[K][j]:8.3f}" for K in KS))
say("\nargmin over s0 (quadratic fit of RMS² on s0 in [0.40, 0.60]) and the minimum value, per K:")
for K in KS:
    msk = (S0 >= 0.40) & (S0 <= 0.60); c2, c1, c0 = np.polyfit(S0[msk], rms[K][msk] ** 2, 2); arg = -c1 / (2 * c2)
    res[K] = dict(argmin=float(arg), curvature=float(c2), rms_at_half=float(rms[K][int(np.argmin(abs(S0 - 0.5)))]), rms_min=float(rms[K].min()), grid_argmin=float(S0[int(np.argmin(rms[K]))]))
    say(f"  K = {K:6d}: argmin s0 = {arg:.5f}   grid argmin {S0[int(np.argmin(rms[K]))]:.3f}   RMS(0.5) = {res[K]['rms_at_half']:.4f}   RMS² curvature = {c2:.2f}")
# control: the same scan with the imaginary parts displaced at random by +-0.45 (K = 5000): what the output is if the t_n are not the zeros
rng = np.random.default_rng(20261202); gam_c = gam + rng.uniform(-0.45, 0.45, len(gam))
KS_save = KS; KS = [5000]; Cc = build(gam_c); rc = np.sqrt(np.mean((resid + 2 * Cc[5000]) ** 2, axis=1)); KS = KS_save
say("\nCONTROL (what the scan returns if the t_n are NOT the zeros): t_n displaced at random by ±0.45 (K = 5000, seed 20261202)")
say("  s0      RMS true t   RMS displaced t")
for s0 in (0.30, 0.40, 0.50, 0.60, 0.70):
    j = int(np.argmin(abs(S0 - s0))); say(f"  {s0:5.3f}  {rms[5000][j]:9.3f}   {rc[j]:9.3f}")
np.savez(HERE / "zeros25k_rms.npz", S0=S0, ctrl=rc, **{f"K{K}": rms[K] for K in KS})
res["control"] = dict(rms_half_true=float(rms[5000][int(np.argmin(abs(S0 - .5)))]), rms_half_displaced=float(rc[int(np.argmin(abs(S0 - .5)))]), argmin_displaced=float(S0[int(np.argmin(rc))]))
# the fluctuation exponent of the primes, to 1.5e6
say("\nfluctuation of the primes: max |psi(x) − x| over dyadic windows [2^k, 2^(k+1)), slope of ln(max) on ln(x)  (no zeros used)")
mx, xx = [], []
for kk in range(5, 20):
    a, b = 2 ** kk, 2 ** (kk + 1); idx = np.arange(a, min(b, LIM)); mx.append(np.max(np.abs(psi[idx] - idx))); xx.append(a)
say("  windows (x, max|psi−x|): " + "; ".join(f"{x}:{m:.1f}" for x, m in zip(xx, mx)))
sl = np.polyfit(np.log(xx), np.log(mx), 1)[0]; sl_hi = np.polyfit(np.log(xx[7:]), np.log(mx[7:]), 1)[0]
say(f"  slope over x = 32 ... 524288: {sl:.4f};   over x = 4096 ... 524288: {sl_hi:.4f}")
res["exponent"] = dict(all=float(sl), high=float(sl_hi))
say(f"\nelapsed {time.time()-t0:.0f} s")
(HERE / "zeros25k_scan.json").write_text(json.dumps(dict(sha256=sha, n=len(gam), T=float(gam[-1]), res={str(k): v for k, v in res.items()}), indent=1))
(HERE / "output_zeros25k_scan.txt").write_text("\n".join(out) + "\n")
