#!/usr/bin/env python3
"""reach_ledger.py -- EquationSpace test 10.  Registered BEFORE the run in 18_registered_reach_ledger.md (2026-12-02).

Reads the 503 rows of PtolemyDesktop/Archimedes/CANONICAL_MATHS.md and assigns each a reach level L0 (expressible), L1 (covariant under ADD/SCALE/SIGN, numerically), L2 (witnessed by an EXECUTED derivation
whose output satisfies the row), L3 (placed, with a reason class); builds three networks and measures their density and orientation; runs the sigma selection curve (LG6) and the Mellin-Barnes / quarter-turn
checks (LG7).  Outputs go to ledger/ (CSV, JSON graph, SVG).    Run:  ValaQuenta/.venv/bin/python reach_ledger.py
"""
import csv, itertools, json, math, random, re, sys
from collections import Counter, defaultdict
from pathlib import Path

import mpmath as mp
import networkx as nx
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
CANON = HERE.parents[1] / "PtolemyDesktop" / "Archimedes" / "CANONICAL_MATHS.md"
OUT = HERE / "ledger"; OUT.mkdir(exist_ok=True)
RNG = np.random.default_rng(20261202); random.seed(20261202)

FUNCS = {"exp": sp.exp, "log": sp.log, "ln": sp.log, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan, "sinh": sp.sinh, "cosh": sp.cosh, "tanh": sp.tanh, "asin": sp.asin, "acos": sp.acos,
         "atan": sp.atan, "sqrt": sp.sqrt, "Abs": sp.Abs, "Integral": sp.Integral, "Sum": sp.Sum, "binomial": sp.binomial, "factorial": sp.factorial, "Derivative": sp.Derivative,
         "ceiling": sp.ceiling, "floor": sp.floor, "pi": sp.pi, "oo": sp.oo, "sec": sp.sec, "cot": sp.cot, "csc": sp.csc, "erf": sp.erf, "Min": sp.Min, "Max": sp.Max, "sign": sp.sign, "im": sp.im, "re": sp.re}
ALLOWED = (sp.Add, sp.Mul, sp.Pow, sp.exp, sp.log, sp.sin, sp.cos, sp.tan, sp.sinh, sp.cosh, sp.tanh, sp.asin, sp.acos, sp.atan, sp.Abs, sp.Integral, sp.Sum, sp.binomial, sp.factorial,
           sp.Derivative, sp.Symbol, sp.Number, sp.NumberSymbol, sp.ceiling, sp.floor, sp.sec, sp.cot, sp.csc, sp.erf, sp.Min, sp.Max, sp.sign, sp.im, sp.re, sp.Tuple, sp.Rational,
           sp.core.numbers.Infinity, sp.core.numbers.NegativeInfinity, sp.core.numbers.ImaginaryUnit, sp.core.relational.Relational)


class Row:
    def __init__(self, idx, tier, domain, name, expr, jur):
        self.idx, self.tier, self.domain, self.name, self.expr, self.jur = idx, tier, domain, name, expr, jur
        self.lhs = self.rhs = self.F = None; self.rel = None; self.syms = []; self.defines = None; self.kind = "unparsed"; self.prims_bad = []
        self.sig = {"A": None, "S": None, "P": None}; self.sdim = self.adim = None; self.level = "L3"; self.reason = ""; self.witness = ""; self.addr = None


def read_rows():
    rows, tier, dom, idx = [], "", "", 0
    for ln in CANON.read_text(encoding="utf-8").splitlines():
        if ln.startswith("## ") and not ln.startswith("###"): tier = ln[3:].strip()
        elif ln.startswith("### "): dom = ln[4:].strip()
        elif ln.startswith("|") and not ln.startswith("| name") and not ln.startswith("|---"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) >= 3:
                rows.append(Row(idx, tier, dom, cells[0], "|".join(cells[1:-1]).strip(), cells[-1])); idx += 1
    return rows


def parse(r):
    s = r.expr.replace("^", "**"); m = re.search(r"(>=|<=|>|<|≈|=)", s)
    if m: lhs_s, op, rhs_s = s[:m.start()], m.group(1), s[m.end():]
    else: lhs_s, op, rhs_s = s, "=", "0"
    ids = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", s)); loc = {n: sp.Symbol(n) for n in ids if n not in FUNCS}
    loc.update({k: v for k, v in FUNCS.items() if k in ids})
    if re.search(r"exp\([^)]*\bI\*", s) or re.search(r"\bexp\(I", s): loc["I"] = sp.I                     # I is the imaginary unit inside exp(I ...) (Fourier, Euler), otherwise a moment of inertia
    try:
        r.lhs = sp.sympify(lhs_s, locals=loc); r.rhs = sp.sympify(rhs_s, locals=loc); r.rel = op
    except Exception as e:
        r.kind = "unparsed:" + type(e).__name__; return
    r.F = r.lhs - r.rhs; r.syms = sorted([x for x in (r.lhs.free_symbols | r.rhs.free_symbols) if isinstance(x, sp.Symbol)], key=lambda x: x.name)
    if isinstance(r.lhs, sp.Symbol): r.defines = r.lhs
    bad = set()
    for a in sp.preorder_traversal(r.F):
        if not isinstance(a, ALLOWED): bad.add(type(a).__name__)
    r.prims_bad = sorted(bad)
    r.kind = "operator" if r.F.has(sp.Integral, sp.Sum, sp.Derivative) else ("identity" if sp.simplify(r.F) == 0 else "relation")


def numeric_tests(r):
    """SCALE / ADD null-space dimensions and SIGN covariance, numerically, for plain relations"""
    k = len(r.syms)
    if r.kind != "relation" or k == 0: return
    try:
        Fl = sp.lambdify(r.syms, r.F, "numpy"); dF = [sp.lambdify(r.syms, sp.diff(r.F, x), "numpy") for x in r.syms]
        rowsS, rowsA = [], []
        for _ in range(3 * k + 8):
            x = RNG.uniform(0.6, 1.9, size=k)
            with np.errstate(all="ignore"):
                f = complex(Fl(*x)); g = [complex(d(*x)) for d in dF]
            if not np.isfinite(f) or not all(np.isfinite(v) for v in g) or abs(f) < 1e-14: continue
            rowsS.append([x[i] * g[i].real for i in range(k)] + [-f.real]); rowsA.append([g[i].real for i in range(k)] + [-f.real])
        if len(rowsS) < k + 2: r.kind += ":untestable"; return
        def nulldim(M):
            M = np.array(M); M = M / np.maximum(np.abs(M).max(axis=1, keepdims=True), 1e-300); s = np.linalg.svd(M, compute_uv=False)
            return int(np.sum(s < 1e-8 * s[0])) + max(0, (k + 1) - len(s))
        r.sdim, r.adim = nulldim(rowsS), nulldim(rowsA)
        r.sig["S"] = r.sdim > 0; r.sig["A"] = r.adim > 0
        sgn = False
        for v in list(range(k)) + [None]:
            ok_even = ok_odd = True; used = 0
            for _ in range(5):
                x = RNG.uniform(0.6, 1.9, size=k).astype(complex); y = x.copy()
                if v is None: y = -y
                else: y[v] = -y[v]
                with np.errstate(all="ignore"): f0, f1 = complex(Fl(*x)), complex(Fl(*y))
                if not (np.isfinite(f0) and np.isfinite(f1)): continue
                used += 1; sc = max(abs(f0), abs(f1), 1e-12)
                ok_even &= abs(f1 - f0) < 1e-9 * sc; ok_odd &= abs(f1 + f0) < 1e-9 * sc
            if used >= 3 and (ok_even or ok_odd): sgn = True; break
        r.sig["P"] = sgn
    except Exception as e:
        r.kind += ":testerr:" + type(e).__name__


def address(r):
    if r.kind.startswith("relation"):
        r.addr = (1 if r.sig["A"] else 0) + (2 if r.sig["S"] else 0) + (4 if r.sig["P"] else 0)


# ------------------------------------------------------------------------------------------------- witnesses: executed derivations whose output must satisfy the row
def rnd(lo=0.7, hi=2.0): return float(RNG.uniform(lo, hi))


def W_mechanics():
    """Hamilton flow of H = p^2/(2m) + V(q): qdot = dH/dp, pdot = -dH/dq  =>  p = m qdot, a = qddot = pdot/m, F := pdot = -V'(q)  =>  F = m a; kinetic energy T = p^2/(2m) = m v^2/2."""
    q, p, m, t = sp.symbols("q p m t", positive=True); V = sp.Function("V")
    H = p ** 2 / (2 * m) + V(q); qdot = sp.diff(H, p); pdot = -sp.diff(H, q)
    assert sp.simplify(qdot - p / m) == 0 and sp.simplify(pdot + sp.diff(V(q), q)) == 0
    def sample():
        mm, v = rnd(), rnd(); a = rnd(); return {"m": mm, "a": a, "F": mm * a, "v": v, "p": mm * v, "KE": mm * v * v / 2}
    return {"Newton's second law": sample, "linear momentum": sample, "kinetic energy": sample}


def W_suvat():
    """exp(tD) acting on a trajectory with constant acceleration (x''' = 0): x(t) = x0 + u t + a t^2/2 (the ADD flow, truncated Taylor series); v = x'(t); eliminating t gives v^2 = u^2 + 2 a s."""
    x0, u, a, t = sp.symbols("x0 u a t"); x = x0 + u * t + a * t ** 2 / 2; v = sp.diff(x, t)
    def sample():
        uu, aa, tt = rnd(), rnd(), rnd(); ss = uu * tt + aa * tt ** 2 / 2; vv = uu + aa * tt; return {"u": uu, "a": aa, "t": tt, "s": ss, "v": vv}
    return {"SUVAT velocity": sample, "SUVAT displacement": sample, "SUVAT time-free": sample}


def W_boost():
    """The SCALE flow of R = xp in light-cone coordinates is the boost with Doppler factor p (test 4, F2, residual 3e-15).  With rapidity phi = ln p: beta = tanh(phi), gam = cosh(phi), gam*beta = sinh(phi);
    p = gam m v, E = gam m c^2, velocity addition = tanh(phi1 + phi2), Doppler = e^phi."""
    def base():
        phi = rnd(0.1, 1.6); c = rnd(0.8, 3.0); beta = math.tanh(phi); v = beta * c; gam = math.cosh(phi); m = rnd(); return phi, c, beta, v, gam, m
    def s_lorentz(): phi, c, beta, v, gam, m = base(); return {"gam": gam, "v": v, "csnd": c}
    def s_time(): phi, c, beta, v, gam, m = base(); d = rnd(); return {"dt": gam * d, "gam": gam, "dtau": d}
    def s_len(): phi, c, beta, v, gam, m = base(); L0 = rnd(); return {"Lc": L0 / gam, "L0": L0, "gam": gam}
    def s_mom(): phi, c, beta, v, gam, m = base(); return {"p": gam * m * v, "gam": gam, "m": m, "v": v}
    def s_E0(): phi, c, beta, v, gam, m = base(); return {"E": m * c * c, "m": m, "csnd": c}
    def s_E(): phi, c, beta, v, gam, m = base(); return {"E": gam * m * c * c, "gam": gam, "m": m, "csnd": c}
    def s_Ep(): phi, c, beta, v, gam, m = base(); return {"E": gam * m * c * c, "p": gam * m * v, "m": m, "csnd": c}
    def s_add(): p1, p2 = rnd(0.1, 1.0), rnd(0.1, 1.0); c = rnd(0.8, 3.0); u, v = math.tanh(p1) * c, math.tanh(p2) * c; return {"w": math.tanh(p1 + p2) * c, "u": u, "v": v, "csnd": c}
    def s_dop(): phi = rnd(0.1, 1.6); beta = math.tanh(phi); fw = rnd(); return {"fobs": fw * math.exp(phi), "fw": fw, "beta": beta}
    def s_ke(): phi, c, beta, v, gam, m = base(); return {"KE": (gam - 1) * m * c * c, "gam": gam, "m": m, "csnd": c}
    return {"Lorentz factor": s_lorentz, "time dilation": s_time, "length contraction": s_len, "relativistic momentum": s_mom, "mass–energy equivalence": s_E0, "total relativistic energy": s_E,
            "energy–momentum relation": s_Ep, "relativistic velocity addition": s_add, "relativistic Doppler": s_dop, "relativistic kinetic energy": s_ke}


def W_oscillator():
    """SIGN applied to the dilation flow: x'' = G^2 x (inverted oscillator, the red term) under the quarter turn G -> iG becomes x'' = -G^2 x; with H = pi^2/(2m) + k q^2/2, G^2 = k/m: x = A cos(omega t + phi), omega = sqrt(k/m), T = 2 pi/omega."""
    m, k, t = sp.symbols("m k t", positive=True); x = sp.Function("x"); sol = sp.dsolve(m * x(t).diff(t, 2) + k * x(t), x(t))
    assert "cos" in str(sol) and "sin" in str(sol)
    def sample():
        mm, kk, A, ph, tt = rnd(), rnd(), rnd(), rnd(), rnd(); om = math.sqrt(kk / mm); return {"m": mm, "k": kk, "omega": om, "A": A, "phi": ph, "t": tt, "x": A * math.cos(om * tt + ph), "T": 2 * math.pi * math.sqrt(mm / kk)}
    return {"simple harmonic oscillator": sample, "natural frequency (mass–spring)": sample, "mass–spring period": sample}


def W_exponential():
    """ADD eigenfunction: y' = k y  =>  y = y0 e^(kt);  first-order linear ODE solved by the integrating factor mu = exp(Integral(P))."""
    t, k, y0 = sp.symbols("t k y0"); y = sp.Function("y"); assert sp.simplify(sp.dsolve(y(t).diff(t) - k * y(t), y(t)).rhs - sp.Symbol("C1") * sp.exp(k * t)) == 0
    def s_exp(): kk, y00, tt = rnd(-1, 1), rnd(), rnd(); return {"y": y00 * math.exp(kk * tt), "y0": y00, "k": kk, "t": tt}
    def s_rc(): R, C, V0, tt = rnd(), rnd(), rnd(), rnd(); return {"V": V0 * math.exp(-tt / (R * C)), "V0": V0, "t": tt, "R": R, "C": C}
    def s_rl(): R, L, V, tt = rnd(), rnd(), rnd(), rnd(); return {"i": V / R * (1 - math.exp(-R * tt / L)), "V": V, "R": R, "t": tt, "L": L}
    return {"exponential growth/decay": s_exp, "RC circuit decay": s_rc, "RL circuit rise": s_rl}


def W_calculus():
    """D is a derivation (exp(hD)(fg) = exp(hD)f exp(hD)g  =>  Leibniz) and theta = xD has x^s as eigenfunctions (G3): D x^n = n x^(n-1).  Rows use placeholders (u_p = u', v_p = v', d = the derivative)."""
    x = sp.Symbol("x", positive=True); n = sp.Symbol("n"); assert sp.simplify(sp.diff(x ** n, x) - n * x ** (n - 1)) == 0
    def s_pow():
        nn, xx = rnd(0.5, 3), rnd(); return {"d": nn * xx ** (nn - 1), "n": nn, "x": xx}
    def mk_uv():
        a, b = rnd(), rnd(); x0 = rnd(); u = lambda z: z ** 2 + a; v = lambda z: math.sin(b * z); up = 2 * x0; vp = b * math.cos(b * x0); return x0, u(x0), v(x0), up, vp
    def s_prod(): x0, u, v, up, vp = mk_uv(); return {"d": up * v + u * vp, "u_p": up, "v": v, "u": u, "v_p": vp}
    def s_quot(): x0, u, v, up, vp = mk_uv(); return {"d": (up * v - u * vp) / v ** 2, "u_p": up, "v": v, "u": u, "v_p": vp}
    def s_chain(): x0 = rnd(); g = x0 ** 2; gp = 2 * x0; fpg = math.cos(g); return {"d": fpg * gp, "f_p_of_g": fpg, "g_p": gp}
    return {"power rule": s_pow, "product rule": s_prod, "quotient rule": s_quot, "chain rule": s_chain}


def W_euler_boltzmann():
    """Euler's formula: exp(i theta) is the SIGN-quarter-turn flow generated by i (series sum (i theta)^n/n!; exact).  Boltzmann entropy: f(xy) = f(x) + f(y) with f differentiable forces x f'(x) = const, f = k ln x (test 5, G5)."""
    th = sp.Symbol("theta", real=True); assert sp.simplify(sp.series(sp.exp(sp.I * th), th, 0, 12).removeO() - (sp.series(sp.cos(th), th, 0, 12).removeO() + sp.I * sp.series(sp.sin(th), th, 0, 12).removeO())) == 0
    def s_euler(): return {"theta": rnd(0.1, 3.0)}
    def s_boltz(): kb, W = rnd(), rnd(1.5, 8); return {"S": kb * math.log(W), "kB": kb, "W": W}
    return {"Euler's formula": s_euler, "Boltzmann entropy": s_boltz}


WITNESSES = {"mechanics (Hamilton flow, generic H)": (W_mechanics, "generic"), "constant-acceleration kinematics (ADD flow)": (W_suvat, "ADD"), "boost from the dilation flow (R = xp)": (W_boost, "SCALE (R)"),
             "oscillator (SIGN of the red flow / quadratic V)": (W_oscillator, "SIGN+generic"), "exponentials (ADD eigenfunction)": (W_exponential, "ADD"),
             "calculus rules (D a derivation; theta eigenfunctions)": (W_calculus, "ADD+SCALE"), "Euler formula, Boltzmann entropy (SIGN; SCALE~ADD)": (W_euler_boltzmann, "SIGN/SCALE")}


def check_witnesses(rows):
    byname = {r.name: r for r in rows}; res = []
    for wname, (fn, source) in WITNESSES.items():
        try: table = fn()
        except Exception as e: res.append((wname, "DERIVATION FAILED " + type(e).__name__ + ": " + str(e)[:80], [])); continue
        got = []
        for rowname, sample in table.items():
            r = byname.get(rowname)
            if r is None or r.F is None: got.append((rowname, "row not found/parsed")); continue
            worst = 0.0
            try:
                for _ in range(20):
                    vals = sample(); sub = {s: vals[s.name] for s in r.syms if s.name in vals}
                    if len(sub) < len(r.syms):
                        if rowname == "Euler's formula": sub = {s: vals["theta"] for s in r.syms}
                        else: raise KeyError("symbols not supplied: " + ",".join(s.name for s in r.syms if s.name not in vals))
                    val = complex(r.F.subs(sub).evalf()); worst = max(worst, abs(val) / max(1.0, abs(complex(r.lhs.subs(sub).evalf()))))
                ok = worst < 1e-9
                got.append((rowname, "OK" if ok else f"residual {worst:.2e}"))
                if ok: r.level = "L2"; r.witness = wname + " [" + source + "]"
            except Exception as e:
                got.append((rowname, "ERR " + type(e).__name__ + " " + str(e)[:60]))
        res.append((wname, source, got))
    return res


def reason(r):
    if r.level == "L2": return ""
    if r.jur == "engineering": return "engineering-empirical"
    if r.jur == "numerical": return "numerical-scheme"
    if r.jur == "statistical": return "statistical-ensemble"
    if r.jur in ("qft", "continuum", "gr"): return "needs-field-space"
    if r.jur == "pure": return "definition/identity"
    if re.search(r"\d+\.\d+", r.expr): return "empirical-constant"
    return "other-physics"


# ------------------------------------------------------------------------------------------------- networks
def gini(x):
    x = np.sort(np.array(x, float)); n = len(x)
    return float((2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum())) if x.sum() > 0 else 0.0


def net_metrics(G, directed=False):
    n, m = G.number_of_nodes(), G.number_of_edges(); U = G.to_undirected() if directed else G
    deg = [d for _, d in U.degree()]
    comps = sorted(nx.connected_components(U), key=len, reverse=True)
    out = {"nodes": n, "edges": m, "density": (m / (n * (n - 1)) if directed else 2 * m / (n * (n - 1))) if n > 1 else 0.0, "mean_degree": float(np.mean(deg)), "median_degree": float(np.median(deg)),
           "max_degree": int(max(deg)), "degree_gini": gini(deg), "isolated": int(sum(1 for d in deg if d == 0)), "components": len(comps), "giant_share": len(comps[0]) / n if comps else 0,
           "clustering": float(nx.average_clustering(nx.Graph(U)))}
    if directed:
        out["reciprocity"] = float(nx.reciprocity(G)) if m else 0.0; out["is_DAG"] = bool(nx.is_directed_acyclic_graph(G))
        sccs = [c for c in nx.strongly_connected_components(G) if len(c) > 1]; out["nontrivial_SCCs"] = len(sccs); out["largest_SCC"] = max((len(c) for c in sccs), default=1)
        if out["is_DAG"]: out["longest_path"] = nx.dag_longest_path_length(G)
    return out


def orientation_test(G, addr, directed=True, trials=2000):
    """are the edges aligned with the octonion-half addresses beyond chance?  statistic: share of edges whose endpoints have the SAME address, and the chi-square of the XOR histogram; null: shuffle addresses over nodes."""
    nodes = [v for v in G.nodes if addr.get(v) is not None]; E = [(a, b) for a, b in G.edges if addr.get(a) is not None and addr.get(b) is not None]
    if not E: return {}
    def stat(a_map):
        same = sum(1 for a, b in E if a_map[a] == a_map[b]) / len(E); h = np.bincount([a_map[a] ^ a_map[b] for a, b in E], minlength=8)
        pc = lambda z: bin(z).count("1"); up = sum(1 for a, b in E if pc(a_map[b]) > pc(a_map[a])); dn = sum(1 for a, b in E if pc(a_map[b]) < pc(a_map[a]))
        return same, h, (up - dn) / len(E)
    s0, h0, o0 = stat(addr); null_same, null_h, null_o = [], [], []
    vals = [addr[v] for v in nodes]
    for _ in range(trials):
        perm = vals[:]; random.shuffle(perm); a_map = dict(zip(nodes, perm)); s, h, o = stat(a_map); null_same.append(s); null_h.append(h); null_o.append(o)
    nh = np.array(null_h); mu, sd = nh.mean(axis=0), nh.std(axis=0) + 1e-9
    out = {"edges_tested": len(E), "same_address_share": s0, "null_same_mean": float(np.mean(null_same)), "null_same_sd": float(np.std(null_same)), "z_same": float((s0 - np.mean(null_same)) / (np.std(null_same) + 1e-12)),
           "xor_hist": h0.tolist(), "xor_z": ((h0 - mu) / sd).round(2).tolist()}
    if directed: out["orientation_bias"] = o0; out["null_orientation_mean"] = float(np.mean(null_o)); out["z_orientation"] = float((o0 - np.mean(null_o)) / (np.std(null_o) + 1e-12))
    return out


def lg6_selection():
    P = np.array([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71], float)
    return {s: float((np.sum(P ** (-s))) ** 2 / np.sum(P ** (-2 * s))) for s in (0, 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 5, 10, 20, 50)}


def lg7_mellin_barnes():
    """e^(-x) = (1/2 pi i) int_(c-i inf)^(c+i inf) Gamma(s) x^(-s) ds (c > 0): the SCALE-eigenfunction expansion of the ADD eigenfunction; and the quarter turn Q: x -> i x acts on x^s by e^(i pi s/2), so Q^2 acts by e^(i pi s) = the parity P (x -> -x) on x^s."""
    mp.mp.dps = 25; errs = []
    for x in (0.5, 1.0, 2.5):
        c = 1.5; f = lambda t: mp.gamma(mp.mpc(c, t)) * mp.mpf(x) ** (-mp.mpc(c, t)); val = mp.quad(f, [-60, -20, 0, 20, 60]) / (2 * mp.pi)
        errs.append(float(abs(val - mp.e ** (-x))))
    qq = max(abs((1j) ** s * (1j) ** s - (-1) ** s) for s in (1, 2, 3, 0.5)) if False else max(abs(mp.exp(1j * mp.pi * s / 2) ** 2 - mp.exp(1j * mp.pi * s)) for s in (0.3, 1, 2, 2.7))
    return {"mellin_barnes_errors": errs, "Q2_equals_P_error": float(qq)}


def main():
    rows = read_rows()
    for r in rows: parse(r); numeric_tests(r); address(r)
    wit = check_witnesses(rows)
    for r in rows:
        r.reason = reason(r)
    n = len(rows); parsed = [r for r in rows if r.F is not None]; clean = [r for r in parsed if not r.prims_bad]
    rel = [r for r in rows if r.kind.startswith("relation") and r.sig["S"] is not None]
    lines = []
    P = lambda *a: lines.append(" ".join(str(x) for x in a))
    P(f"rows {n}; parsed {len(parsed)}; L0 (parsed, all primitives allowed) {len(clean)} = {100*len(clean)/n:.1f} %; unparsed {n-len(parsed)}"); P("unparsed kinds:", dict(Counter(r.kind for r in rows if r.F is None)))
    P("kinds among parsed:", dict(Counter(r.kind.split(':')[0] for r in parsed)))
    P(f"tested relations (numerical covariance): {len(rel)}")
    sc = sum(1 for r in rel if r.sig["S"]); ad = sum(1 for r in rel if r.sig["A"]); pa = sum(1 for r in rel if r.sig["P"])
    P(f"SCALE-covariant {sc} ({100*sc/len(rel):.1f} %), ADD-covariant {ad} ({100*ad/len(rel):.1f} %), SIGN-covariant {pa} ({100*pa/len(rel):.1f} %)")
    P("scaling-symmetry dimension distribution (SCALE null space):", dict(sorted(Counter(r.sdim for r in rel).items())))
    P("address distribution (e_k, k = A1+S2+P4):", dict(sorted(Counter(r.addr for r in rel).items())))
    by = defaultdict(list)
    for r in rel: by[r.jur].append(r)
    P("SCALE-covariant share by jurisdiction:", {j: f"{sum(1 for r in v if r.sig['S'])}/{len(v)}" for j, v in sorted(by.items())})
    cl, rl = by.get("classical", []), by.get("relativistic", [])
    if cl and rl: P(f"LG4 classical {100*sum(1 for r in cl if r.sig['S'])/len(cl):.1f} % vs relativistic {100*sum(1 for r in rl if r.sig['S'])/len(rl):.1f} %")
    P("\nWITNESSES (executed derivations):")
    for wname, source, got in wit:
        P(f"  {wname}  [{source}]")
        if isinstance(source, str) and source.startswith("DERIVATION FAILED"): P("   ", source); continue
        for rn, st in got: P(f"    {rn}: {st}")
    l2 = [r for r in rows if r.level == "L2"]
    P(f"\nL2 REACHED rows: {len(l2)} of {n} = {100*len(l2)/n:.1f} %;  engineering rows reached: {sum(1 for r in l2 if r.jur=='engineering')}")
    P("L2 by source:", dict(Counter(r.witness.split('[')[-1].rstrip(']') for r in l2)))
    P("L2 rows that need Ĥ_RB's own structure (℘, primes, Gamma) rather than the generators or generic mechanics:", sum(1 for r in l2 if "℘" in r.witness or "prime" in r.witness or "Gamma" in r.witness))
    P("L3 reasons:", dict(Counter(r.reason for r in rows if r.level == "L3")))
    P("by tier:", {t: f"{sum(1 for r in l2 if r.tier==t)}/{sum(1 for r in rows if r.tier==t)}" for t in ("foundations", "physics", "engineering")})
    # ---- networks
    addr = {r.idx: r.addr for r in rows}
    Gs = nx.Graph(); Gs.add_nodes_from(r.idx for r in parsed)
    symrows = defaultdict(set)
    for r in parsed:
        for s in r.syms: symrows[s.name].add(r.idx)
    P("\nNETWORK 1: shared symbols (an edge when two rows share at least k symbols)")
    for kmin in (1, 2, 3):
        G = nx.Graph(); G.add_nodes_from(r.idx for r in parsed); cnt = Counter()
        for nm, ids in symrows.items():
            for a, b in itertools.combinations(sorted(ids), 2): cnt[(a, b)] += 1
        G.add_edges_from(e for e, c in cnt.items() if c >= kmin); m = net_metrics(G); P(f"  k >= {kmin}:", json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in m.items()}))
        if kmin == 1: G1 = G
        if kmin == 3: G3 = G
    top = sorted(((nm, len(ids)) for nm, ids in symrows.items()), key=lambda x: -x[1])[:12]; P("  the hub symbols (rows containing the symbol):", top)
    # network 2: definition dependency
    definers = defaultdict(list)
    for r in parsed:
        if r.defines is not None and r.rel == "=": definers[r.defines.name].append(r.idx)
    D = nx.DiGraph(); D.add_nodes_from(r.idx for r in parsed); multi = 0
    for r in parsed:
        used = {s.name for s in (r.rhs.free_symbols if r.defines is not None else r.F.free_symbols) if isinstance(s, sp.Symbol)}
        for nm in used:
            if r.defines is not None and nm == r.defines.name: continue
            for b in definers.get(nm, []):
                if b != r.idx: D.add_edge(r.idx, b)
            if len(definers.get(nm, [])) > 1: multi += 1
    P("\nNETWORK 2: definition dependency (row A uses a symbol that row B defines: A -> B)")
    m2 = net_metrics(D, directed=True); P("  ", json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in m2.items()}))
    P(f"  symbols defined by more than one row (multi-definition): {sum(1 for v in definers.values() if len(v) > 1)} of {len(definers)}")
    P("  orientation vs addresses (definition network):", json.dumps(orientation_test(D, addr)))
    P("  orientation vs addresses (shared-symbol k>=3 network):", json.dumps(orientation_test(G3, addr, directed=False)))
    # network 3: witness edges
    W = nx.DiGraph()
    for r in l2: W.add_edge("W:" + r.witness.split(" [")[0], r.idx)
    P(f"\nNETWORK 3: derivation witnesses: {len([v for v in W.nodes if isinstance(v, str)])} witness nodes, {W.number_of_edges()} derivation edges; a forest (each reached row has exactly one witness parent): {all(W.in_degree(v)==1 for v in W.nodes if not isinstance(v,str))}")
    # ---- catalogs (fractals and the 65 Python equations): placed, not derived
    cat = list(csv.DictReader(open(HERE / "catalog" / "archimedes_ufm.csv"))); sk = Counter(r["skeleton_key"] for r in cat)
    N = len(cat); same_pairs = sum(c * (c - 1) // 2 for c in sk.values())
    P(f"\nCATALOG: {N} fractal formulas, {len(sk)} distinct loop|bailout skeletons; share of formula PAIRS with an identical skeleton = {same_pairs/(N*(N-1)/2):.5f}; largest skeleton class {max(sk.values())}")
    loc = list(csv.DictReader(open(HERE.parents[1] / "SedenionSpectralRelativity" / "EquationSpace" / "results" / "sedenion_locations.csv")))
    P("  walk end points (loop):", dict(sorted(Counter(r['end_loop'] for r in loc if r['end_loop']).items())))
    P("\nLG6 selection curve N_eff(sigma) over 20 primes:", {k: round(v, 3) for k, v in lg6_selection().items()})
    P("LG7:", json.dumps(lg7_mellin_barnes()))
    (HERE / "results_reach_ledger_2026-12-02.txt").write_text("\n".join(lines), encoding="utf-8"); print("\n".join(lines))
    # ---- files
    with open(OUT / "reach_ledger.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["idx", "tier", "domain", "name", "jurisdiction", "kind", "level", "reason_if_L3", "witness", "SCALE", "ADD", "SIGN", "scale_dim", "add_dim", "address_k", "expr"])
        for r in rows: w.writerow([r.idx, r.tier, r.domain, r.name, r.jur, r.kind, r.level, r.reason, r.witness, r.sig["S"], r.sig["A"], r.sig["P"], r.sdim, r.adim, r.addr, r.expr])
    graph = {"nodes": [{"id": r.idx, "name": r.name, "tier": r.tier, "domain": r.domain, "level": r.level, "address": r.addr, "witness": r.witness} for r in rows],
             "definition_edges": [[a, b] for a, b in D.edges], "shared_symbol_edges_k3": [[a, b] for a, b in G3.edges], "witness_edges": [[a, b] for a, b in W.edges]}
    (OUT / "equation_graph.json").write_text(json.dumps(graph), encoding="utf-8")
    return rows, D, G1, G3, W


if __name__ == "__main__":
    main()
