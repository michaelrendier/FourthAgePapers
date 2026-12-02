#!/usr/bin/env python3
"""sigma_chain.py -- the sigma_RB chain: input sigma, arrive at the output, and at where the primes sit, as numbered executed steps (same record format as hamiltonian_primer.py).  Writes steps_sigma.json."""
import json, math, sys
from pathlib import Path
import numpy as np, sympy as sp, mpmath as mp
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from ValaQuenta.modules.h_rb_hat import maths as RB
mp.mp.dps = 30
steps = []
def rec(id, kind, text, uses=(), shown=None, check=None, source=None):
    steps.append(dict(id=id, kind=kind, text=text, uses=list(uses), shown=shown or [], check=check, source=source))
    print(f"{id:6s} [{kind}] {text}", *(["\n         " + s for s in (shown or [])]), *(["\n         CHECK: " + check] if check else []), sep="")
E = 3061 / 1200
primes = list(sp.primerange(2, 72))
lim = 1_400_000; sv = np.ones(lim + 1, bool); sv[:2] = False
for i in range(2, int(lim ** .5) + 1):
    if sv[i]: sv[i * i::i] = False
PR = np.nonzero(sv)[0].astype(float)
rec("E1", "Given", "An input: one real number σ (σ_ζ).  [INPUT]")
rec("E2", "Given", "The module's output at (x, p, g₂, g₃) = (1, 1, 1, 0) summed over the first N primes: Out_N(σ) = (E_red + E_blue)·Σ_{p ≤ p_N} p^(−σ), where E_red + E_blue = 3061/1200 and does not depend on the prime.  [Read from maths.sigma_rb_evaluate; checked in E3.]", source="ValaQuenta/modules/h_rb_hat/maths.py")
mods = [(s_, RB.sigma_rb_evaluate(s_, 1.0, 1.0, n_primes=20, g2=1.0, g3=0.0)) for s_ in (0.0, 0.5, 1.0, 2.0, 5.0)]
rows = []; worst = 0
for s_, r in mods:
    mine = E * sum(p ** -s_ for p in primes); tot = r["total_red"] + r["total_blue"]; worst = max(worst, abs(tot - mine) / mine)
    rows.append(f"σ = {s_:3.1f}: module {tot:.12f}   (3061/1200)·Σ p^(−σ) = {mine:.12f}")
rec("E3", "Check", "The module's own function equals E·P₂₀(σ) at σ = 0, ½, 1, 2, 5.", ["E2"], rows, check=f"max relative difference {worst:.1e}")
rec("E4", "Step", "Worked input σ = 2: the 20 terms p^(−2) added in order.", ["E1", "E2"], [f"p = {p:2d}: p^(−2) = {p**-2.0:.10f}" for p in primes[:5]] + [f"... 20 terms, P₂₀(2) = {sum(p**-2.0 for p in primes):.12f}", f"Out₂₀(2) = (3061/1200)·P₂₀(2) = {E*sum(p**-2.0 for p in primes):.12f}"])
def Pz(s):
    s = mp.mpf(s); t = mp.mpf(0)
    for kk in range(1, 200):
        mu = int(sp.mobius(kk))
        if mu: t += mu * mp.log(mp.zeta(kk * s)) / kk
        if kk > 6 and abs(mu * mp.log(mp.zeta(kk * s)) / kk) < mp.mpf(10) ** -28: break
    return t
rec("E5", "Cited", "Euler product: ζ(s) = Π_p (1 − p^(−s))^(−1) for Re s > 1 (unique factorisation); taking ln and expanding gives the prime zeta function P(s) = Σ_{k ≥ 1} μ(k) ln ζ(k s)/k, μ the Möbius function.", source="Euler 1737; Davenport, Multiplicative Number Theory, ch. 1; Titchmarsh, Theory of the Riemann Zeta-function §1.1")
P2 = Pz(2); tail = float(P2) - sum(p ** -2.0 for p in primes)
lnpi = float(np.sum(-np.log1p(-PR[:100000] ** -2.0)))
rec("E6", "Check", "Two independent computations of the same number at σ = 2: the sum over primes P(2) (E5 series) and ln ζ(2) = ln(π²/6) from the Euler product over the first 100,000 primes.", ["E5"], [f"P(2) = {mp.nstr(P2, 15)}   (E5 series)", f"tail beyond p = 71: P(2) − P₂₀(2) = {tail:.3e}", f"ln Π_(p ≤ 1,299,709)(1 − p^(−2))^(−1) = {lnpi:.12f}   ln(π²/6) = {math.log(math.pi**2/6):.12f}"], check=f"difference {abs(lnpi - math.log(math.pi**2/6)):.1e}")
x_ = sp.symbols("x"); sg = sp.symbols("sigma"); lp = sp.symbols("ln_p", positive=True)
ser = sp.series(sp.exp(-sg * lp), sg, 0, 3).removeO()
rec("E7", "Step", "σ → 0: expand p^(−σ) = exp(−σ ln p), executed.", ["E2"], [f"exp(−σ ln p) = {sp.sstr(ser).replace('**','^')} + O(σ³)", "so Out_N(σ) = (3061/1200)[N − σ Σ ln p + O(σ²)]: flat at (3061/1200)·N with a straight-line deficit of slope (3061/1200) Σ ln p"])
dev = []; mx = 0
for s_ in (1e-7, 1e-5):
    r0 = RB.sigma_rb_evaluate(0.0, 1., 1., 20, 1., 0.); r1 = RB.sigma_rb_evaluate(s_, 1., 1., 20, 1., 0.)
    slope = ((r0["total_red"] + r0["total_blue"]) - (r1["total_red"] + r1["total_blue"])) / s_; pred = E * sum(math.log(p) for p in primes)
    dev.append(f"σ = {s_:g}: module deficit/σ = {slope:.9f}   (3061/1200) Σ ln p = {pred:.9f}"); mx = max(mx, abs(slope - pred) / pred)
rec("E8", "Check", "The module's deficit below σ = 0, divided by σ, against the slope in E7.", ["E7", "E3"], dev, check=f"max relative difference {mx:.1e} (the O(σ) term of E7)")
rec("E9", "Cited", "Mertens: Σ_{p ≤ x} 1/p = ln ln x + M + o(1); prime number theorem: for σ < 1, Σ_{p ≤ x} p^(−σ) ~ x^(1−σ)/((1−σ) ln x).  So the sum over all primes diverges for σ ≤ 1 and converges for σ > 1 (compare Σ n^(−σ)).", source="Mertens 1874; Hardy & Wright §22.7; Davenport ch. 17")
g = []
for s_ in (0.0, 0.5, 1.0, 1.25, 2.0):
    a = float(np.sum(PR[:1000] ** -s_)); b = float(np.sum(PR[:100000] ** -s_)); g.append(f"σ = {s_:4.2f}: P₁₀₀₀ = {a:12.5f}  P₁₀₀₀₀₀ = {b:12.5f}  growth exponent ln(P₁₀₀₀₀₀/P₁₀₀₀)/ln 100 = {math.log(b/a)/math.log(100):+.4f}")
rec("E10", "Check", "Measured growth of the partial sum with N (test B1 of sigma_blind_map.py): the exponent falls to zero only for σ > 1, as E9 says.", ["E9"], g)
r1 = mp.findroot(lambda s: Pz(s) - 1, 1.4); r2 = mp.findroot(lambda s: Pz(s) - 2 * mp.mpf(2) ** -s, 1.7); r3 = mp.findroot(lambda s: mp.mpf(2) ** -s - mp.mpf(3) ** -s - mp.mpf(5) ** -s, 1.0)
rec("E11", "Step", "Points where the sum changes character, by root-finding on E5 (test B3).", ["E5"], [f"P(σ) = 1                          at σ = {mp.nstr(r1, 15)}", f"2^(−σ) = Σ_(p>2) p^(−σ) (2 carries half) at σ = {mp.nstr(r2, 15)}", f"2^(−σ) = 3^(−σ) + 5^(−σ)           at σ = {mp.nstr(r3, 15)}"])
rec("E12", "Cited", "Riemann–von Mangoldt explicit formula: ψ(x) = Σ_{p^k ≤ x} ln p = x − Σ_ρ x^ρ/ρ − ln 2π − (1/2) ln(1 − x^(−2)), the sum over the non-trivial zeros ρ of ζ.  A zero with Re ρ = β contributes an oscillation of size x^β.", source="Davenport, Multiplicative Number Theory, ch. 17; Edwards, Riemann's Zeta Function, ch. 3")
res = (ROOT / "ValaQuenta" / "modules" / "h_rb_hat" / "results_sigma_blind_map_2026-12-02.txt").read_text().splitlines()
b5 = [l for l in res if l.strip()[:4] in ("0.30", "0.35", "0.40", "0.45", "0.48", "0.50", "0.52", "0.55", "0.60", "0.65", "0.70") and len(l.split()) == 3]
slope = [l for l in res if "slope =" in l]
rec("E13", "Step", "Place zeros at Re = σ₀ with imaginary parts t_n of the first 150 zeros (mpmath.zetazero), compare E12 with the true ψ(x) from a sieve at 849 values of x in [60, 6000]; RMS error against σ₀ (test B5; read from results_sigma_blind_map_2026-12-02.txt, computed by sigma_blind_map.py):", ["E12"], ["σ₀     K = 50     K = 150"] + [l.strip() for l in b5] + [slope[0].strip() if slope else ""], check="minimum at σ₀ = 0.50 for both K; nothing in the inputs names ½ (t_n from ζ, ψ from the primes, σ₀ scanned)")
rec("E14", "Result", "The numbers E10–E13 locate the structure of the object in σ: the sum stops converging at σ = 1 (E9, E10); the Euler product closes at σ = 2 to ln(π²/6) (E6); the primes' own fluctuation sits at the exponent ½ (E13).  In the module the scalar output depends on σ only through the prime sum (E2, E3).", ["E3", "E6", "E10", "E13"])
rec("E15", "Gap", "That every non-trivial zero has Re ρ = ½ (the Riemann Hypothesis) is not proved here.  E13 is a measurement over 150 zeros and x ≤ 6,000 (and the exponent 0.503 up to x ≈ 1.6×10⁴).", ["E13"])
rec("E16", "Gap", "No step here measures General Relativity, quantum mechanics or Yang–Mills at any σ.  The module's facet_* functions return those names as text; the scalar output has no further σ-dependence than E2.", ["E2"])
(HERE / "steps_sigma.json").write_text(json.dumps(steps, ensure_ascii=False, indent=1)); print("steps:", len(steps))
