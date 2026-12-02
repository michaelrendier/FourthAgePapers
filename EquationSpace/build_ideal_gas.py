#!/usr/bin/env python3
"""build_ideal_gas.py -- construct the ideal gas law from F = ma and S = Q/T (Cody 2026-12-02: "how do you build the ideal gas law from F=ma and S=Q/t?").  Every step is executed with sympy; each INPUT beyond the two laws is labelled.
Operations used: F = m a (Newton 2); a = dv/dt; impulse = F dt; P = F/A; the first law dU = delta Q - P dV; dS = delta Q / T (the second operation; T is what S = Q/T DEFINES).
INPUTS not in the two laws (named, because the derivation fails without them):  I1 elastic specular wall collisions;  I2 N non-interacting identical particles, isotropic velocity distribution;  I3 an energy–volume dependence S(E, V) of the gas, supplied by counting states (S = k ln W), the step that gives T a scale;  k_B is the constant that I3 carries."""
import sympy as sp
m, v, L, N, T, k, P, V, E, Q, S0 = sp.symbols("m v L N T k P V E Q S0", positive=True)
vx2 = sp.symbols("vx2", positive=True)                                   # mean of v_x^2 over the N particles
print("STEP 1  F = ma on one wall collision (I1): the velocity component v_x reverses, so the impulse is  J = m*(v_x - (-v_x)) = 2 m v_x")
J = 2 * m * sp.symbols("v_x", positive=True); vxs = sp.symbols("v_x", positive=True)
print("   a = dv/dt  =>  F dt = m dv  (the integrated form of F = m a): J =", J)
print("STEP 2  in a box of side L a particle returns to the same wall every  dt = 2L/v_x,  so the mean force is  F1 = J/dt =", sp.simplify(J / (2 * L / vxs)))
F1 = sp.simplify(J / (2 * L / vxs))
print("STEP 3  N particles (I2), P = F/A with A = L^2, V = L^3:   P =", end=" ")
Pexpr = sp.simplify(N * (m * vx2 / L) / L ** 2); print(Pexpr, " => P V =", sp.simplify(Pexpr * L ** 3), "  with mean v_x^2 = <v^2>/3 (I2, isotropy):  P V = (1/3) N m <v^2> = (2/3) E_kin,  E_kin = N m <v^2>/2")
Ek = sp.symbols("E_kin", positive=True)
PV = sp.Rational(2, 3) * Ek
print("        RESULT of F = ma alone:   P V = (2/3) E_kin     [no temperature has appeared: it cannot, F = ma has no heat in it]")
print("STEP 4  the second operation, dS = delta Q / T, with the first law dU = delta Q - P dV, gives  dS = (dU + P dV)/T,  i.e.  (dS/dU)_V = 1/T  and  (dS/dV)_U = P/T.")
S = sp.Function("S")
print("STEP 5  I3: the entropy of N free particles in volume V with energy E counts phase-space volume V^N E^(3N/2): S = k (N ln V + (3N/2) ln E) + S0")
Sexpr = k * (N * sp.log(V) + sp.Rational(3, 2) * N * sp.log(E)) + S0
invT = sp.diff(Sexpr, E); PoverT = sp.diff(Sexpr, V)
print("        1/T = dS/dE =", sp.simplify(invT), " => E =", sp.simplify(sp.solve(sp.Eq(1 / T, invT), E)[0]), "  (= 3/2 N k T)")
print("        P/T = dS/dV =", sp.simplify(PoverT), " => P V = N k T")
Esol = sp.solve(sp.Eq(1 / T, invT), E)[0]
chk = sp.simplify((PoverT * T * V) - N * k * T)
print("   CHECK (symbolic): P V - N k T =", sp.simplify(PoverT * T * V - N * k * T))
print("   CONSISTENCY of the two routes: from step 3, P V = (2/3) E_kin; with E_kin = E = (3/2) N k T from step 5:  P V =", sp.simplify(sp.Rational(2, 3) * Esol), " — equals N k T:", sp.simplify(sp.Rational(2, 3) * Esol - N * k * T) == 0)
print("\nWHAT IS DERIVED: P V = (2/3) E_kin from F = ma (+ I1, I2); P V = N k T from S = Q/T (+ I3).  Their agreement is a check between independent routes; neither input route contains the other's result.")
print("WHAT IS NOT DERIVED: the scale of T (k_B). I3 carries it: k is the constant in S = k ln W, a cited/defined constant (CODATA 1.380649e-23 J/K, exact since 2019), not derived from F = ma or S = Q/T.")
print("FAILURE KEPT: with F = ma and S = Q/T alone (no I3), P V = (2/3) E_kin is the most that follows; the equation of state needs a state-counting or an equipartition postulate.")
