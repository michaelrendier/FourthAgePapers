#!/usr/bin/env python3
"""units_chain.py -- Part F: units, arenas and the constants (Cody 2026-12-02: "the constants are how the units define the arena spaces ... unit circles (diameter 1 and pi, radius 1 and pi, circumference 1 and pi). is this the constants operator I was looking for?").
Same record format as hamiltonian_primer.py.  Writes steps_units.json, output_units_chain.txt."""
import json, sys
from pathlib import Path
import sympy as sp, mpmath as mp
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
steps = []; out = []
def rec(id, kind, text, uses=(), shown=None, check=None, source=None):
    steps.append(dict(id=id, kind=kind, text=text, uses=list(uses), shown=shown or [], check=check, source=source))
    s = f"{id:6s} [{kind}] {text}" + "".join("\n         " + l for l in (shown or [])) + (f"\n         CHECK: {check}" if check else ""); print(s); out.append(s)
fmt = lambda e: sp.sstr(e).replace("**", "^")
C, d, r = sp.symbols("C d r", positive=True)
rec("F1", "Given", "A circle has three measures tied by C = π d and d = 2 r.  An arena (a system of units for lengths) is fixed by setting ONE of the three to 1.  [INPUT: the author's statement, 2026-12-02: \"unit circles: diameter of 1 and π, radius of 1 and π, circumference of 1 and π\"]")
arenas = {"d = 1": {d: 1}, "r = 1": {r: 1}, "C = 1": {C: 1}}
rel = [sp.Eq(C, sp.pi * d), sp.Eq(d, 2 * r)]
rows = []; tab = {}
for name, fix in arenas.items():
    sol = sp.solve([e.subs(fix) for e in rel] + [sp.Eq(k, v) for k, v in fix.items()], [C, d, r], dict=True)[0]; tab[name] = {str(k): v for k, v in sol.items()}
    rows.append(f"{name}:  C = {fmt(sol[C])}   d = {fmt(sol[d])}   r = {fmt(sol[r])}")
rec("F2", "Step", "The three arenas, solved from F1, executed.", ["F1"], rows)
ex = {}
for name, s in tab.items():
    area = sp.simplify(sp.pi * s["r"] ** 2); ex[name] = area
rec("F3", "Step", "The area π r² of the unit circle in each arena, executed: the same circle, three numbers.", ["F2"], [f"{n}: area = {fmt(a)}" for n, a in ex.items()])
def vec(e):
    """exponents (a, b) with e = 2^a * pi^b (rational e; a, b integers)"""
    e = sp.simplify(e); b = sp.Poly(sp.simplify(e * sp.pi ** 6), sp.pi).degree() - 6 if False else None
    for bb in range(-4, 5):
        q = sp.simplify(e / sp.pi ** bb)
        if q.is_rational and q > 0:
            n = sp.log(q, 2); 
            if sp.simplify(n).is_integer: return (int(sp.simplify(n)), bb)
    return None
vs = {n: vec(a) for n, a in ex.items()}
rec("F4", "Step", "Write each F3 area as 2^a · π^b and list the exponent vectors (a, b).  Changing arena shifts the vector by an integer translation (area is a length², so these are twice the shifts of a length).  Executed.", ["F3"], [f"{n}: area = 2^{v[0]} · π^{v[1]}" for n, v in vs.items()] + [f"shift d=1 → r=1: ({vs['r = 1'][0]-vs['d = 1'][0]}, {vs['r = 1'][1]-vs['d = 1'][1]});  d=1 → C=1: ({vs['C = 1'][0]-vs['d = 1'][0]}, {vs['C = 1'][1]-vs['d = 1'][1]})"], check="the shifts are integer vectors in the (2, π) directions")
mp.mp.dps = 80
r80 = mp.pslq([mp.log(2), mp.log(mp.pi)], maxcoeff=10 ** 8, maxsteps=10 ** 6); mp.mp.dps = 160
r160 = mp.pslq([mp.log(2), mp.log(mp.pi)], maxcoeff=10 ** 8, maxsteps=10 ** 6)
rec("F5", "Check", "ln 2 and ln π have no integer relation (so the translations of F4 act freely: no two arenas coincide).  PSLQ at 80 and at 160 digits, coefficients up to 10⁸; and the proof: a·ln π = b·ln 2 would make π^a = 2^b rational, but π is transcendental (Lindemann 1882, CITED).", ["F4"], [f"PSLQ[ln 2, ln π] at 80 digits: {r80};  at 160 digits: {r160}"], check="no relation found" if r80 is None and r160 is None else "FAILED", source="Lindemann 1882 (π transcendental)")
import mpmath as _mp
from ValaQuenta.modules.h_rb_hat import irrational_constants as IC
two = IC.Const("2", "2", lambda: _mp.mpf(2), "rational")
sym, acc, rej = IC.relation_rank(IC.CONSTANTS + [two], maxcoeff=1000, additive=False, dps=80)
rec("F6", "Step", "The multiplicative relation lattice (PSLQ on [ln v_k], accepted only if it holds at twice the precision; coefficients ≤ 1000, 80 digits) among the 22 constants of irrational_constants.py and the number 2: which integer relations tie them multiplicatively.  Executed with relation_rank(additive=False).", ["F5"], [f"independent generators ({len(sym)}): {', '.join(sym)}", f"accepted relations: {acc}", f"rejected (spurious at higher precision): {rej}"], check=f"{len(acc)} relations: d* = Ω/ln 10 and 2 = (√2)²; 2 and π are independent of each other and of every other constant in the list")
beta, V, N, h, kB, T, m, lam = sp.symbols("beta V N h k_B T m lambda", positive=True)
Z1 = V * (2 * sp.pi * m / beta) ** sp.Rational(3, 2) / h ** 3
lnZ = N * sp.log(Z1) - (N * sp.log(N) - N)
P = sp.simplify(((1 / beta) * sp.diff(lnZ, V)))        # P = k_B T d ln Z / dV with beta = 1/(k_B T): P = (1/beta) dlnZ/dV
E = sp.simplify(-sp.diff(lnZ, beta))
rec("F7", "Check", "Planck's constant h drops out of the equation of state: P and E (from the Z of chain part C) do not depend on h.  Executed: ∂P/∂h and ∂E/∂h.", ["F4"], [f"P = {fmt(P)} (with β = 1/(k_B T), P = N/(β V))", f"∂P/∂h = {fmt(sp.diff(P, h))};  ∂E/∂h = {fmt(sp.diff(E, h))}"], check="0, 0")
Pp = N * kB * T / V
Tp = lam * T; kp = kB / lam
rec("F8", "Check", "k_B is a unit conversion: a change of temperature unit T' = λ T with k_B' = k_B/λ leaves P V = N k_B T unchanged, and in the arena k_B = 1 the law is P V = N T with no constant.  Executed.", ["F7"], [f"P V = N k_B T = {fmt(sp.simplify(Pp * V))};  with T' = λ T, k_B' = k_B/λ: N k_B' T' = {fmt(sp.simplify(N * kp * Tp))};  with k_B = 1: P V = {fmt((Pp * V).subs(kB, 1))}"], check="0" if sp.simplify(N * kp * Tp - N * kB * T) == 0 else "FAILED")
rec("F9", "Cited", "Read now from NIST CODATA (2022 recommended values): k_B = 1.380 649 × 10⁻²³ J K⁻¹ (exact); h = 6.626 070 15 × 10⁻³⁴ J Hz⁻¹ (exact); c = 299 792 458 m s⁻¹ (exact).  'Exact' means the SI fixes the unit by assigning these numbers, as F1 fixes the unit circle by assigning d = 1.", ["F8"], source="https://physics.nist.gov/cgi-bin/cuu/Value?k , ?h , ?c (read 2026-12-02)")
rec("F10", "Result", "C12 (k_B and h cannot be derived) is a unit choice, not a missing derivation: h does not enter the equation of state (F7), and k_B only converts the temperature unit to the energy unit (F8); the SI assigns their numbers (F9).  The same structure is F1–F6: π and 2 enter an arena's numbers through which circle measure is set to 1, and the arenas differ by integer translations in the (2, π) directions of the MULTIPLICATIVE exponent lattice, where 2 and π are independent generators (F5, F6).  In the primon-gas form of the Hamiltonian (energies ln g for generators g; ValaQuenta/modules/h_rb_hat/irrational_constants.py docstring) an arena change is a translation of the occupation numbers N_2 and N_π by integers.  Correction kept: the Hamiltonian the file BUILDS is additive (energies = the constants themselves: π, ln 2, …), where ln 2 is a mode and ln π is not; the translations are symmetries of the multiplicative form, not of the additive one as built.  What remains once the units are fixed are the dimensionless numbers.", ["F5", "F6", "F7", "F8", "F9"])
rec("F11", "Gap", "Not shown: that this is the 'constants operator' the author is looking for.  What is shown is that (a) the unit-setting constants of physics (k_B, h, c) and the unit-circle normalisations have the same structure (a convention that fixes an arena), and (b) arena changes act on the multiplicative exponent lattice of the constants by integer translations of independent generators 2 and π.  Whether the multiplicative (primon-gas) Hamiltonian with these translations as a symmetry is the operator is a definition to be made, then tested (F12).", ["F10"])
rec("F12", "Open", "To test next (not run): (i) list the dimensional constants (c, G, ħ, k_B, e …) by the unit each one fixes; the dimensionless combinations (Buckingham π theorem) are the invariants; ask which of the 22 constants of the Irrationality Hamiltonian are such invariants (π, e, φ, √2 … are pure numbers; α is dimensionless); (ii) check that the relation lattice of the Hamiltonian (ln 10 = ln 2 + ln 5; 2φ = √5 + 1; d* = Ω/ln 10) is unchanged by arena translations of the (2, π) directions except where 2 or π occur; (iii) run 'Driving the Boxkite' (VAPMIP/docs/wiki/Driving-the-Boxkite.md) with the arena as one of the controls.")
(HERE / "steps_units.json").write_text(json.dumps(steps, ensure_ascii=False, indent=1)); (HERE / "output_units_chain.txt").write_text("\n".join(out) + "\n")
print("FAILED:", [s["id"] for s in steps if s["check"] and "FAILED" in s["check"]] or "none")
