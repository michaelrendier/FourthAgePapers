#!/usr/bin/env python3
"""zeros25k_checks.py -- independent checks on the 25,000-zero file before it is used (output_zeros25k_checks.txt, zeros25k_checks.json).
 1. the file's sha256 equals the hash RHP recorded when it made the file (results.json["A"]["hp_sha256"]);
 2. the first 5 zeros against mpmath.zetazero (a different routine from the siegelz root-finder RHP used);
 3. 60 zeros chosen across the whole file: Hardy's Z(t) changes sign across gamma_k ± 1e-6 (so Z has a zero there, i.e. zeta(1/2 + i gamma_k) = 0), computed here with mpmath.siegelz;
 4. the smooth part of the zero count at T = gamma_25000 + 0.035: N(T) ≈ θ(T)/π + 1 against 25,000 (the remainder S(T) is the part Backlund's count in RHP stage B computes exactly)."""
import hashlib, json
from pathlib import Path
import mpmath as mp
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
mp.mp.dps = 32
ZF = ROOT / "RiemannHypothesisProof" / "data" / "zeros_25000_hp.tsv"
R = json.loads((ROOT / "RiemannHypothesisProof" / "experiments" / "zeros25k" / "results.json").read_text())
rows = [l.split("\t") for l in ZF.read_text().splitlines()[1:]]; g = [mp.mpf(r[1]) for r in rows]
out = []; say = lambda s: (print(s), out.append(s))
sha = hashlib.sha256(ZF.read_bytes()).hexdigest()
say(f"1. sha256 of the file   {sha}\n   RHP results.json A      {R['A']['hp_sha256']}\n   equal: {sha == R['A']['hp_sha256']}")
d = [abs(g[i] - mp.zetazero(i + 1).imag) for i in range(5)]
say("2. first 5 zeros against mpmath.zetazero: max |difference| = " + mp.nstr(max(d), 5))
idx = [int(round(i * (25000 - 1) / 59)) for i in range(60)]
bad = []
for i in idx:
    a, b = mp.siegelz(g[i] - mp.mpf("1e-6")), mp.siegelz(g[i] + mp.mpf("1e-6"))
    if a * b >= 0: bad.append(i + 1)
say(f"3. Z(t) sign change across gamma_k ± 1e-6 for 60 zeros spread over k = 1 ... 25000: failures {len(bad)} {bad}")
T = g[-1] + mp.mpf("0.035"); Ns = mp.siegeltheta(T) / mp.pi + 1
say(f"4. T = {mp.nstr(T, 12)}: theta(T)/pi + 1 = {mp.nstr(Ns, 12)}   (the zero count is 25000; the difference is S(T) = {mp.nstr(25000 - Ns, 6)}, which Backlund's method bounds and RHP stage B computes)")
json.dump(dict(sha_equal=sha == R['A']['hp_sha256'], first5_max_diff=float(max(d)), signchange_failures=bad, n_checked=60, N_smooth=float(Ns)), open(HERE / "zeros25k_checks.json", "w"))
(HERE / "output_zeros25k_checks.txt").write_text("\n".join(out) + "\n")
