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
D = HERE
chk = json.loads((D / "zeros25k_checks.json").read_text()); scan = json.loads((D / "zeros25k_scan.json").read_text()); ref = json.loads((D / "zeros25k_refine.json").read_text())
RHPR = json.loads((ROOT / "RiemannHypothesisProof" / "experiments" / "zeros25k" / "results.json").read_text())
txt = lambda f: [l.rstrip() for l in (D / f).read_text().splitlines()]
rec("E13", "Given", "The zeros: RiemannHypothesisProof/data/zeros_25000_hp.tsv, γ₁ … γ₂₅₀₀₀ to 32 digits, γ₁ = 14.134725…, γ₂₅₀₀₀ = 21942.5924… (T), made in-house by RHP experiments/zeros25k_rerun.py stage A (mpmath siegelz root of each zero).  [INPUT; checked in E14]", source="RiemannHypothesisProof/experiments/zeros25k/README.md")
rec("E14", "Check", "Independent checks on the file before it is used (zeros25k_checks.py): its sha256 against the hash RHP recorded; the first five zeros against mpmath.zetazero (a different routine); Hardy's Z(t) changes sign across γ_k ± 10⁻⁶ for 60 zeros spread over k = 1 … 25,000 (so ζ(½ + iγ_k) = 0 there); the smooth zero count θ(T)/π + 1 at T = γ₂₅₀₀₀ + 0.035.", ["E13"], txt("output_zeros25k_checks.txt"), check=f"hash equal: {chk['sha_equal']}; first-5 difference {chk['first5_max_diff']:.1e}; sign-change failures {len(chk['signchange_failures'])} of {chk['n_checked']}")
rec("E15", "Cited", "RHP stage A and B (computed there, by RiemannHypothesisProof/experiments/zeros25k_rerun.py; read from results.json now): every one of the 25,000 zeros re-found with a sign change of Z and strictly increasing (A: failures {0}, table error ≤ {1:.1e}); Backlund's exact count N(T) = θ(T)/π + 1 + S(T) evaluated at the mid-gap above every 50th zero and above the 25,000th, {2} heights, count wrong at {3} of them, N at the top = {4:.0f}, next zero 21942.6611.  A count N(T) equal to the number of zeros found on the line means no zero with 0 < Im ρ < T lies off the line (a computation, not a proof of the Hypothesis for larger T).".format(RHPR["A"]["failures"], RHPR["A"]["table_err_max"], RHPR["B"]["heights"], RHPR["B"]["count_wrong"], RHPR["B"]["final_N"]), ["E13"], source="Backlund 1914; Turing 1953; RHP results.json A, B")
rec("E16", "Step", "The scan of E12 on all the zeros: place zeros at Re = σ₀, imaginary parts γ_n from E13, K = 150, 1,000, 5,000, 25,000 of them, true ψ(x) from a sieve, 3,340 values of x in [60.5, 3400.5] (below T/2π = 3492, the range the zeros resolve one integer at a time, RHP stage C); RMS of ψ_true − ψ_formula (zeros25k_scan.py):", ["E12", "E13"], [l for l in txt("output_zeros25k_scan.txt") if l.startswith("  ") and ("s0" in l or l.strip()[:5] in ("0.300", "0.350", "0.400", "0.450", "0.500", "0.550", "0.600", "0.650", "0.700"))], check="RMS at σ₀ = 0.500 falls from 2.996 (K = 150) to 0.184 (K = 25,000); at 0.45 it stays at 3.25 and at 0.55 at 4.82")
rec("E17", "Step", "Refinement near the minimum: K = 25,000, σ₀ from 0.480 to 0.520 in steps of 0.001 (zeros25k_refine.py).", ["E16"], [l for l in txt("output_zeros25k_refine.txt") if l[:5] in ("0.495", "0.496", "0.497", "0.498", "0.499", "0.500", "0.501", "0.502", "0.503", "0.504", "0.505") or l.startswith("grid") or l.startswith("local")], check=f"grid minimum σ₀ = {ref['grid_argmin']:.3f}, RMS {ref['rms_min']:.4f}; local fit {ref['local_fit_argmin']:.5f}")
rec("E18", "Gap", "The wide quadratic fit of E16 (RMS² on σ₀ in [0.40, 0.60]) returned 0.4795 for every K.  That is an artefact: RMS²(σ₀) is not a parabola (the response grows like x^(2σ₀), so the left and right slopes differ).  The measurement is the grid minimum (0.500 at step 0.005 and at step 0.001); the local fit in E17 (±0.005) gives 0.49978.  The 0.0002 offset from ½ is below what this method can resolve with a finite K and x ≤ 3,400; it is not a finding.", ["E16", "E17"])
rec("E19", "Check", "CONTROL (Prime Directive #5: what does the scan return if the zeros are not the zeros?): the same scan with every γ_n displaced at random by up to ±0.45, K = 5,000 (seed 20261202).", ["E16"], [l for l in txt("output_zeros25k_scan.txt") if l.startswith("  s0      RMS true") or l.strip()[:5] in ("0.300", "0.400", "0.500", "0.600", "0.700")][-6:], check="with displaced γ_n the RMS at σ₀ = 0.5 is 12.67, against 0.622 for the true γ_n: the minimum belongs to the zeros, not to the method")
rec("E20", "Step", "The primes alone, without any zero: the fluctuation max |ψ(x) − x| in dyadic windows [2^k, 2^(k+1)), k = 5 … 19, and the slope of its logarithm on ln x (sieve to 1.5×10⁶).", ["E12"], [l for l in txt("output_zeros25k_scan.txt") if l.startswith("  windows") or l.startswith("  slope")], check=f"slope {scan['res']['exponent']['all']:.4f} over x = 32 … 524,288 ({scan['res']['exponent']['high']:.4f} over x ≥ 4,096)")
rec("E21", "Result", "With 25,000 zeros (:CALCULATED): the error of reconstructing the primes from the zeros is smallest when the zeros are placed at Re = ½.  The minimum is V-shaped: RMS 0.184 at σ₀ = 0.500, 0.415 at 0.495, 0.453 at 0.505, 3.25 at 0.45, 4.82 at 0.55.  It sharpens as K grows: with 150 zeros the minimum value is 2.996 and the V is wide (4.32 at 0.45, 5.47 at 0.55), with 1,000 it is 1.544, with 5,000 it is 0.622 (E16).  It vanishes when the γ_n are displaced (E19: 12.67 at ½).  The size of the primes' own fluctuation grows with slope 0.498 in ln x from x = 32 to 5×10⁵ (0.478 for x ≥ 4,096) (E20).  The step from E2 to here: the scalar output depends on σ only through the prime sum (E3); the prime sum stops converging at σ = 1 (E10); and the primes' own structure is read off at Re = ½.", ["E3", "E10", "E14", "E16", "E17", "E19", "E20"])
rec("E22", "Gap", "That every non-trivial zero has Re ρ = ½ (the Riemann Hypothesis) is not proved here.  E15 (cited from RHP) gives a computed statement up to T = 21,942.59 (no zero off the line with 0 < Im ρ < T); E16–E21 measure where the primes sit using those 25,000 zeros and x ≤ 3,400; neither says anything about zeros above T.", ["E15", "E21"])
rec("E23", "Gap", "No step here measures General Relativity, quantum mechanics or Yang–Mills at any σ.  The module's facet_* functions return those names as text; the scalar output has no further σ-dependence than E2.", ["E2"])
(HERE / "steps_sigma.json").write_text(json.dumps(steps, ensure_ascii=False, indent=1)); print("steps:", len(steps))
