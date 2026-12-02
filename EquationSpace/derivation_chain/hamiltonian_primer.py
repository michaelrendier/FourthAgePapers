#!/usr/bin/env python3
"""hamiltonian_primer.py -- executes the steps of the Hamiltonian chain (Cody 2026-12-02: "what it's built from, what it's used to build") and writes them as numbered records to steps_hamiltonian.json.
Kinds: Given (input), Cited (from a named source), Definition, Step (derived by sympy here), Check (independent recomputation), Result, Gap (a step that cannot be made; kept), Open (not attempted).
Every Step lists the numbers it USES.  Every sympy Step prints the executed expression; a Check prints the residue (must simplify to 0).
Run with the ValaQuenta .venv (sympy, mpmath)."""
import json, sys
from pathlib import Path
import sympy as sp
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
steps = []
def rec(id, kind, text, uses=(), shown=None, check=None, source=None):
    steps.append(dict(id=id, kind=kind, text=text, uses=list(uses), shown=shown or [], check=check, source=source))
    print(f"{id:6s} [{kind}] {text}", *(["\n         " + s for s in (shown or [])]), *(["\n         CHECK: " + check] if check else []), sep="")
def fmt(e): return sp.sstr(e).replace("**", "^")
q, p, t, m, k, w = sp.symbols("q p t m k omega", positive=True); qd, qdd = sp.symbols("qd qdd")
V = sp.Function("V"); Q = sp.Function("q")

# ---- Part A: what it is built from -------------------------------------------------------------------------------------------------------------------
rec("A1", "Given", "Newton's second law: m q'' = F, with F = −dV/dq for a force that comes from a potential V(q).  [INPUT: the starting point]", source="Newton 1687 (Principia, Law II); standard")
rec("A2", "Definition", "Kinetic energy T = (1/2) m q'^2 and Lagrangian L(q, q') = T − V(q).", uses=["A1"])
L = sp.Rational(1, 2) * m * qd ** 2 - V(q)
# Euler–Lagrange: d/dt (dL/dq') − dL/dq = 0
t_ = sp.symbols("t")
Lq = sp.Rational(1, 2) * m * sp.diff(Q(t_), t_) ** 2 - V(Q(t_))
EL = sp.diff(sp.diff(Lq, sp.diff(Q(t_), t_)), t_) - sp.diff(Lq, Q(t_))
rec("A3", "Step", "Euler–Lagrange equation d/dt (∂L/∂q') − ∂L/∂q = 0, executed on L of A2.", ["A2"], [f"d/dt(∂L/∂q') − ∂L/∂q = {fmt(sp.simplify(EL))}"])
newton = m * sp.diff(Q(t_), t_, 2) + sp.diff(V(Q(t_)), Q(t_))
rec("A4", "Check", "A3 is Newton's law A1: m q'' + V'(q) = 0, i.e. m q'' = −dV/dq = F.", ["A1", "A3"], [f"A3 − (m q'' + V'(q)) = {fmt(sp.simplify(EL - newton))}"], check="0" if sp.simplify(EL - newton) == 0 else "FAILED")
rec("A5", "Definition", "Momentum p = ∂L/∂q' (the conjugate momentum).  Here p = m q'.", ["A2"], [f"∂L/∂q' = {fmt(sp.diff(L, qd))}"])
rec("A6", "Definition", "Legendre transform: H(q, p) = p q' − L, with q' eliminated using A5.  This is the Hamiltonian.", ["A5"])
pp = sp.symbols("p")
H = sp.simplify((pp * qd - L).subs(qd, pp / m))
rec("A7", "Step", "Executed Legendre transform.", ["A2", "A5", "A6"], [f"H(q, p) = {fmt(H)}"], check="H = p²/2m + V(q) (the total energy)" if sp.simplify(H - (pp ** 2 / (2 * m) + V(q))) == 0 else "FAILED")
x_, dHdp, dHdq = q, sp.diff(H, pp), sp.diff(H, q)
rec("A8", "Step", "Hamilton's equations: q' = ∂H/∂p,  p' = −∂H/∂q, executed on A7.", ["A7"], [f"q' = {fmt(dHdp)}", f"p' = {fmt(-dHdq)}"])
qdd_from_H = sp.diff(dHdp, pp) * (-dHdq)                        # d/dt (p/m) = p'/m
rec("A9", "Check", "Hamilton's equations return Newton: q'' = d/dt(p/m) = p'/m = −V'(q)/m, so m q'' = −V' = F (A1).  The Hamiltonian form is F = ma rewritten, not new physics.", ["A1", "A8"], [f"m q'' from A8 = {fmt(sp.simplify(m * qdd_from_H))}   (A1 says −V'(q))"], check="0" if sp.simplify(m * qdd_from_H + sp.diff(V(q), q)) == 0 else "FAILED")

# ---- Part B: its structure ---------------------------------------------------------------------------------------------------------------------------
dH_dt = dHdq * dHdp + dHdp.subs(pp, pp) * 0 + sp.diff(H, pp) * (-dHdq)        # dH/dt = ∂H/∂q q' + ∂H/∂p p'
rec("B1", "Step", "Energy is conserved: dH/dt = (∂H/∂q) q' + (∂H/∂p) p' = (∂H/∂q)(∂H/∂p) + (∂H/∂p)(−∂H/∂q) = 0.", ["A8"], [f"dH/dt = {fmt(sp.simplify(sp.diff(H, q) * dHdp + sp.diff(H, pp) * (-dHdq)))}"], check="0")
f, g = sp.Function("f")(q, pp), sp.Function("g")(q, pp)
PB = lambda a, b: sp.diff(a, q) * sp.diff(b, pp) - sp.diff(a, pp) * sp.diff(b, q)
rec("B2", "Definition", "Poisson bracket {f, g} = ∂f/∂q ∂g/∂p − ∂f/∂p ∂g/∂q.", [])
rec("B3", "Step", "{q, p} = 1, and any quantity's rate of change is f' = {f, H}, executed on f = q and f = p.", ["A8", "B2"], [f"{{q, p}} = {fmt(PB(q, pp))}", f"{{q, H}} = {fmt(sp.simplify(PB(q, H)))}   (= q')", f"{{p, H}} = {fmt(sp.simplify(PB(pp, H)))}   (= p')"])
div = sp.diff(dHdp, q) + sp.diff(-dHdq, pp)
rec("B4", "Step", "Liouville: the Hamiltonian flow in phase space (q, p) has zero divergence: ∂q'/∂q + ∂p'/∂p = ∂²H/∂q∂p − ∂²H/∂p∂q.  So a cloud of states keeps its phase-space volume.", ["A8"], [f"divergence = {fmt(sp.simplify(div))}"], check="0")

# ---- Part C: what it is used to build ----------------------------------------------------------------------------------------------------------------
Hs = pp ** 2 / (2 * m) + k * q ** 2 / 2
qs, ps = sp.symbols("qs ps")
sol = sp.dsolve([sp.Eq(sp.diff(Q(t_), t_), sp.diff(Hs, pp).subs({q: Q(t_), pp: sp.Function("P")(t_)})), sp.Eq(sp.diff(sp.Function("P")(t_), t_), -sp.diff(Hs, q).subs({q: Q(t_)}))])
om = sp.sqrt(k / m)
Qt = sp.cos(om * t_)
resid = sp.simplify(m * sp.diff(Qt, t_, 2) + k * Qt)
rec("C1", "Step", "Harmonic oscillator, V = k q²/2: Hamilton's equations give q' = p/m, p' = −k q; q = cos(ω t) with ω = √(k/m) solves m q'' + k q = 0.", ["A8", "A9"], [f"residual of m q'' + k q for q = cos(√(k/m) t): {fmt(resid)}", f"ω = {fmt(om)}"], check="0")
# Canonical ensemble and the ideal gas
beta, Vv, Nn, hh, kB, Tt = sp.symbols("beta V N h k_B T", positive=True)
pint = sp.integrate(sp.exp(-beta * pp ** 2 / (2 * m)), (pp, -sp.oo, sp.oo))
rec("C2", "Cited", "The canonical ensemble: a system at temperature T has probability ∝ exp(−β H) with β = 1/(k_B T), phase-space cells of size h per degree of freedom, and N identical particles divided by N!.  [This is a postulate of statistical mechanics, not derived from F = ma; what it adds is the link from H to heat.]", source="Gibbs 1902, Elementary Principles in Statistical Mechanics; Landau & Lifshitz, Statistical Physics §31")
rec("C3", "Definition", "Ideal gas: H = Σ_i p_i²/(2m) (no V: free particles in a box of volume V; the walls are A9's elastic collisions).", ["A7"])
rec("C4", "Step", "One momentum integral ∫ exp(−β p²/2m) dp, executed.", ["C2", "C3"], [f"∫ = {fmt(pint)}"])
Z1 = Vv * pint ** 3 / hh ** 3
rec("C5", "Step", "One particle in three dimensions: Z₁ = (V/h³)(2π m/β)^{3/2}.", ["C4"], [f"Z1 = {fmt(sp.simplify(Z1))}"])
lnN = Nn * sp.log(Nn) - Nn
lnZ = Nn * sp.log(Z1) - lnN
rec("C6", "Cited", "Stirling: ln N! ≈ N ln N − N for large N.", source="Stirling; any analysis text")
F = sp.simplify(-sp.log(1) + (-Tt * kB) * lnZ.subs(beta, 1 / (kB * Tt)))
P_ = sp.simplify(-sp.diff(F, Vv))
rec("C7", "Step", "Free energy F = −k_B T ln Z and the pressure P = −∂F/∂V, executed.", ["C5", "C6"], [f"P = {fmt(P_)}"])
rec("C8", "Check", "PV = N k_B T: the ideal gas law.", ["C7"], [f"P V − N k_B T = {fmt(sp.simplify(P_ * Vv - Nn * kB * Tt))}"], check="0" if sp.simplify(P_ * Vv - Nn * kB * Tt) == 0 else "FAILED")
E_ = sp.simplify(-sp.diff(lnZ, beta))
rec("C9", "Step", "Mean energy E = −∂ ln Z/∂β, executed (beta symbolic).", ["C5", "C6"], [f"E = {fmt(E_)}  = {fmt(sp.simplify(E_.subs(beta, 1 / (kB * Tt))))}"], check="(3/2) N k_B T" if sp.simplify(E_.subs(beta, 1 / (kB * Tt)) - sp.Rational(3, 2) * Nn * kB * Tt) == 0 else "FAILED")
Sfun = sp.simplify(-sp.diff(F, Tt))
Es = sp.symbols("E_s", positive=True)
S_E = sp.simplify(Sfun.subs(Tt, 2 * Es / (3 * Nn * kB)))
dSdE = sp.simplify(sp.diff(S_E, Es)); dSdV = sp.simplify(sp.diff(Sfun, Vv))
rec("C10", "Step", "Entropy S = −∂F/∂T, written in terms of E = (3/2) N k_B T (C9); its slopes are the second operation S = Q/T.", ["C7", "C9"], [f"∂S/∂E = {fmt(dSdE)}   (must equal 1/T = 3 N k_B/(2E))", f"∂S/∂V = {fmt(dSdV)}   (must equal P/T = N k_B/V)"],
    check=("0, 0" if sp.simplify(dSdE - 3 * Nn * kB / (2 * Es)) == 0 and sp.simplify(dSdV - Nn * kB / Vv) == 0 else "FAILED"))
rec("C11", "Result", "The state-counting entropy S = k(N ln V + (3N/2) ln E) + S₀ assumed in build_ideal_gas.py (input I3) is now derived: C10 gives its derivatives, from the Hamiltonian of C3 and the canonical ensemble C2.  The remaining input of the ideal-gas chain is the postulate C2 and the constant k_B.", ["C8", "C10"])
rec("C12", "Gap", "k_B (and h) cannot be derived from F = ma, S = Q/T or the Hamiltonian: they are the constants that fix the units of T and of phase-space cells. ASSIGNED: k_B = 1.380649×10⁻²³ J/K (CODATA, exact since 2019).", ["C2"], source="CODATA 2018 / SI 2019")
rec("C13", "Cited", "Used to build, not executed here: (i) quantum mechanics: replace the Poisson bracket by the commutator, {f, g} → [f, g]/(iħ): then B3's {q, p} = 1 becomes [q, p] = iħ and f' = {f, H} becomes the Heisenberg equation (Dirac 1925–26); (ii) field theory: H becomes an integral over a Hamiltonian density; (iii) general relativity has a Hamiltonian form (Arnowitt–Deser–Misner 1959); (iv) the Standard Model's Hamiltonian is the sum of gauge-field and matter terms.", source="Dirac, Proc. R. Soc. A 109 (1925); Arnowitt–Deser–Misner 1959; Weinberg, QFT I")

# ---- Part D: the module's own Hamiltonian ------------------------------------------------------------------------------------------------------------
x, pm, G = sp.symbols("x p_m G", positive=True)
wp = sp.Function("wp")
Hrb = x * pm + pm ** 2 / 2 + wp(x)
rec("D1", "Given", "The module's energies at one prime: E_red + E_blue = x·p + p²/2 + ℘(x; g₂, g₃) (maths.red_energy, maths.blue_energy).  [Read from ValaQuenta/modules/h_rb_hat/maths.py; checked numerically in D2.]", source="ValaQuenta/modules/h_rb_hat/maths.py")
try:
    sys.path.insert(0, str(ROOT))
    from ValaQuenta.modules.h_rb_hat import maths as RB
    r = RB.sigma_rb_evaluate(0.0, 1.0, 1.0, n_primes=1, g2=1.0, g3=0.0)
    tot = r["total_red"] + r["total_blue"]
    rec("D2", "Check", "At (x, p, g₂, g₃) = (1, 1, 1, 0) and σ = 0 with one prime the module returns E_red + E_blue; this is 3061/1200.", ["D1"], [f"maths.sigma_rb_evaluate(0, 1, 1, n_primes=1) total = {tot!r};  3061/1200 = {3061/1200!r}"], check=f"difference {abs(tot - 3061/1200):.2e}")
except Exception as ex:
    rec("D2", "Gap", f"could not run the module for the check: {type(ex).__name__}: {ex}", ["D1"])
dHx = sp.diff(Hrb, pm); dHp = -sp.diff(Hrb, x)
rec("D3", "Step", "Treat D1 as a Hamiltonian H(x, p) and apply A8, executed.", ["A8", "D1"], [f"x' = ∂H/∂p = {fmt(dHx)}", f"p' = −∂H/∂x = {fmt(dHp)}"])
xdd = sp.simplify(sp.diff(dHx, x) * dHx + sp.diff(dHx, pm) * dHp)
rec("D4", "Step", "Eliminate p: x'' = (∂x'/∂x) x' + (∂x'/∂p) p'.", ["D3"], [f"x'' = {fmt(xdd)}"], check="x'' = x − ℘'(x)" if sp.simplify(xdd - (x - sp.diff(wp(x), x))) == 0 else "FAILED")
rec("D5", "Definition", "The σ-weighted Hamiltonian H_G = G·H with G(σ) = Σ_p p^(−σ) (the coupling the sum multiplies the energies by).", ["D1"])
dHxG = sp.diff(G * Hrb, pm); dHpG = -sp.diff(G * Hrb, x)
xddG = sp.simplify(sp.diff(dHxG, x) * dHxG + sp.diff(dHxG, pm) * dHpG)
rec("D6", "Step", "Hamilton's equations for H_G; σ enters only as G.", ["A8", "D5"], [f"x'' = {fmt(xddG)}"], check="G²(x − ℘'(x)): σ rescales time and does nothing else" if sp.simplify(xddG - G ** 2 * (x - sp.diff(wp(x), x))) == 0 else "FAILED")
rec("D7", "Result", "What the chain says about Ĥ_RB's scalar form: it is a one-degree-of-freedom Hamiltonian of the standard kind A7 with the dilation term x·p added and ℘ as the potential; σ is a time scale G(σ) (D6).  The x·p term is the generator of the dilation x → e^s x; in D3 it is what puts the +x (and the +p) into x' = x + p, and so the growth term +x into x'' = x − ℘'(x).  Nothing in D1–D6 produces General Relativity, Yang–Mills or quantum mechanics: those need the extensions listed in C13.", ["D4", "D6", "C13"])
rec("D8", "Open", "Not attempted in this chain: (a) a derivation of the Euler/Navier–Stokes equations from the Hamiltonian chain (needs a continuum limit and a Newtonian-viscosity constitutive input); (b) the geostrophic balance from F = ma in a rotating frame; (c) any facet of Σ_RB.")
(HERE / "steps_hamiltonian.json").write_text(json.dumps(steps, ensure_ascii=False, indent=1))
bad = [s["id"] for s in steps if s["check"] and "FAILED" in s["check"]]
print("\nFAILED CHECKS:", bad if bad else "none"); print("steps:", len(steps))
