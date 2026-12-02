# EquationSpace test 10: results (2026-12-02). Registered: `18_registered_reach_ledger.md` (committed before the run, `542f635`). Code `reach_ledger.py`, `render_graph.py`; output `results_reach_ledger_2026-12-02.txt`, `ledger/reach_ledger.csv`, `ledger/equation_graph.json`, `ledger/equation_graph.svg`

*Claude Sonnet 5.5, with the author. Source: the 503 rows of `PtolemyDesktop/Archimedes/CANONICAL_MATHS.md`; the 65 Python formulas and 6,268 fractal formulas of test 5 are placed, not re-derived.*

**Question (author, 2026-12-02):** derive every equation in the Archimedes folder from Ĥ_RB, fractals included, as a hypercomplex nodal graph; and: is the network dense, or sparse but hyper-oriented?

## Predictions against results
| | prediction | result | verdict |
|---|---|---|---|
| LG1 | ≥ 90 % parse with allowed primitives | **499 of 503 (99.2 %)**; 4 unparsed (matrix inverse 2×2, argument, residue at a simple pole, ideal reconstruction (sinc)) | confirmed |
| LG2 | 40–80 % SCALE-covariant | **406 of 422 tested relations = 96.2 %** (ADD 24.6 %, SIGN 48.1 %) | **failed as registered**: far more covariant than predicted. Quasi-homogeneity is nearly universal for named laws, so the SCALE mark is the floor, not a discriminator (pure 71/78, classical 88/91, relativistic 10/10, engineering 75/77, quantum 18/18) |
| LG3 | reached ≤ 15 %, 0 engineering | **28 of 503 = 5.6 %**; engineering 0/140; foundations 10/168; physics 18/195 | confirmed |
| LG4 | classical and relativistic differ by < 15 points | 96.7 % vs 100 % | confirmed (the signature does not separate jurisdictions) |
| LG5 | control: the reached rows depend only on the generators and generic mechanics | **0 of the 28 reached rows need ℘, the prime sum or Γ**; all come from the three generators, the dilation flow of R̂ = xp, or Hamilton flow of a generic Hamiltonian | confirmed (EQ4 again: "found in" does not single out Ĥ_RB) |
| LG6 | N_eff(0) = 20, falls monotonically to 1, N_eff(1) in 5–12 | 20.0, 18.47 (σ=¼), 14.29 (½), 9.86 (¾), **6.755 (1)**, 3.77 (1.5), 2.63 (2), 1.79 (3), 1.29 (5), 1.035 (10), 1.001 (20), 1.000 (50) | confirmed |
| LG7 | Mellin–Barnes holds; Q² = P on x^s | e^(−x) = (1/2πi)∫Γ(s)x^(−s)ds to 2×10⁻³³, 1×10⁻³⁴, 2×10⁻²⁷ (x = 0.5, 1, 2.5); e^(iπs/2)² = e^(iπs) exactly | confirmed |

## What was reached (L2: an executed derivation whose output satisfies the row) — 28 rows, 7 derivations
- **Hamilton flow of a generic H = p²/2m + V** (3): Newton's second law, linear momentum, kinetic energy.
- **ADD flow, constant acceleration** (3): the three SUVAT relations.
- **The dilation flow of R̂ = xp as a boost** (10): Lorentz factor, time dilation, length contraction, relativistic momentum, mass–energy, total energy, energy–momentum relation, velocity addition, relativistic Doppler, relativistic kinetic energy (rapidity φ = ln p; β = tanh φ, γ = cosh φ; the Doppler factor of the flow is p, test 4 F2).
- **SIGN applied to the red flow / quadratic V** (3): the simple harmonic oscillator, natural frequency, mass–spring period.
- **ADD eigenfunction** (3 + the integrating factor rows): exponential growth, RC decay, RL rise.
- **D a derivation, θ eigenfunctions** (4): power, product, quotient, chain rule.
- **SIGN quarter-turn, SCALE ≅ ADD** (2): Euler's formula, Boltzmann entropy.
Not reached: 475. Reasons: other physics 155, definition/identity 125, engineering-empirical 85 (by the table's own definition), needs a field-space construction 66, numerical scheme 23, statistical ensemble 19, empirical constant 2, plus the 4 unparsed. **"Derive every equation from Ĥ_RB" is not achieved and is not claimed; what is shown is a repeatable ledger: 5.6 % reached by derivation from the generators, the rest placed with a stated reason.**

## The network: sparse, strongly one-directional, not aligned with the octonion addresses
Addresses (e_k, k = ADD 1 + SCALE 2 + SIGN 4): e0 39, e1 2 (complement rule, phase margin condition), e2 163, e3 40, **e4 0, e5 0**, e6 141, e7 62, not tested (operator forms, identities) 56. SIGN-covariance occurs only together with SCALE.

| network | nodes | edges | density | notes |
|---|---|---|---|---|
| shared symbols, k ≥ 1 | 499 | 6,756 | 5.4 % | mean degree 27; giant component 90 %; clustering 0.58; hubs a, x, m, n, b, r, v |
| shared symbols, k ≥ 2 | 499 | 947 | 0.76 % | giant component 44 % |
| shared symbols, k ≥ 3 | 499 | 119 | 0.10 % | giant component 2.8 % |
| **definition dependency (A uses a symbol B defines: A → B)** | 499 | **1,556** | **0.63 %** | mean degree 6.2, max 46, degree Gini 0.56; **reciprocity 1.2 %** (almost every edge is one-way); not a DAG: 4 strongly connected components, the largest 103 rows (73 of 269 defined symbols have more than one defining row: collisions of names such as E, F, p) |
| derivation witnesses | 7 + 28 | 28 | n/a | a forest: each reached row has one parent |
| fractal catalog | 6,268 | skeleton classes | **0.17 %** of formula pairs share a loop skeleton (4,500 skeletons, largest class 160) | walk end points spread over all 16 (sign, index) values |

Reading: the network is **sparse** (0.6 % directed density; 0.1 % when two rows must share three symbols) and **strongly oriented** (1 % reciprocity), with a few hub symbols. It is **not** hyper-oriented along the octonion addresses: for the definition network the share of edges inside one address (25.2 %) is the same as the shuffled null (26.6 ± 1.7 %, z = −0.79), the orientation bias z = −1.28, and no XOR class stands out after correction for 8 classes (the largest z = 2.76). Rows sharing ≥ 3 symbols do share an address more than chance (43.7 % vs 26.8 %, z = 3.6): similar equations have similar symmetries. The edges are my definitions; a different definition of "edge" would change the numbers.

## Reassessment with the new context
1. **The "interface operator" of test 5 (not found) has a candidate:** Γ is the Mellin overlap between the ADD eigenbasis (e^(λx)) and the SCALE eigenbasis (x^s): e^(−x) = (1/2πi)∫Γ(s)x^(−s)ds (LG7), with the SIGN phase e^(iπs/2) (wiki 148). The open item of 2026-11-20 (SIGN as a quarter turn e₄² = −1 against a half turn P² = +1) closes as an identity on x^s: the quarter turn Q: x → ix acts by e^(iπs/2), Q² = P acts by e^(iπs). `INTERPRETATION` for the identification with e₄.
2. **σ = 0 → σ > 0 selection is measured** (LG6): the participation ratio falls from 20 to 1; at the Yang–Mills pointer σ = 1 about 7 primes are effectively active, by σ = 10 one (the prime 2).
3. **F = ma now has three routes:** dimensional covariance (G6), the Hamilton flow of the module's own scalar energy (x″ = G²(x − ℘′), wiki 150), and the generic Hamilton flow (this ledger). None needs ℘.
4. **σ is an inverse temperature:** Σ_p p^(−σ) is the one-particle partition function of the primon gas (wiki 150 §10), the Euler product its full partition function; the log-primes are the independent axes whose integer coordinates are occupation numbers.
5. **What stays true:** EQ4 and LG5: the reached equations are reached by the grammar, not by Ĥ_RB's own structure; what is specific to Ĥ_RB (℘, the primes, Γ) reaches none of the 503 rows. The facets (GR, Yang–Mills, Navier–Stokes, QM) remain named, not derived.

## Next (not done)
Define "stable" and K (a fourth generator) with the author; replace the symmetry marks by dimension data for the physics rows (G6 for each); the fractal catalog is placed only; ledger the 125 definition/identity rows by proof (a theorem prover pass); detect canonical pairs from source behaviour; an SVG drawn by the author for the shape of the tree (the 2026-11-20 status: "the trees are not what he had in mind").

## Addendum 2026-12-02: is the network an octahedron? (`octahedron_test.py`, not registered; run after the author saw the graph and said "that tree is an octahedron")
The picture looks like a diamond, but the clusters were placed by me (e0 at the top, e4 and e5 empty, the untested rows at the bottom), so the look is partly layout. Data test: collapse the rows into their address clusters and ask whether the cluster graph is an octahedron (K₂,₂,₂: three "struts", the weakest pairs forming a perfect matching, all other pairs connected), against 1,000 shuffles of the addresses.
| network, clusters | weakest perfect matching | matched/other density | null (mean ± sd) | p(null ≤ observed) |
|---|---|---|---|---|
| definition edges, e0 e2 e3 e6 e7 + untested | (e0 e2) (e3 untested) (e6 e7) | 0.864 | 0.855 ± 0.044 | 0.54 |
| definition edges, e0 e1 e2 e3 e6 e7 | (e0 e2) (e1 e3) (e6 e7) | 0.721 | 0.652 ± 0.108 | 0.71 |
| shared symbols k ≥ 3, e0 e2 e3 e6 e7 + untested | (e0 e3) (e2 e7) (e6 untested) | 0.590 | 0.523 ± 0.124 | 0.69 |
**No octahedral strut structure in the data**: the weakest matching is no weaker than chance. No cube locality either: for the occupied addresses, pairs one generator apart (Hamming distance 1) have mean inter-cluster density 12.2×10⁻³ against 15.2×10⁻³ at distance 2. What IS structural: the address cube {ADD, SCALE, SIGN} has six occupied vertices and two empty ones, e4 and e5 (SIGN without SCALE), so SIGN-covariance never occurs without SCALE. An octahedron-shaped layout of the six occupied vertices would be imposed, not found; the strut pairing (which clusters are opposite) is the author's to name.

## Addendum 2: the author's twisted-plane reading (`twist_test.py`, `twist_algebra.py`; drawn by the author in `Ainulindale/wiki/images/archimedes_equation_network-clarification.svg`; not registered, run after the picture arrived)
Reading (author): the four equatorial clusters e7, e2, e3, e6 are the corners of a square that can be read flat (yellow: e7-e2-e3-e6) or twisted (red: e6-e2, e2-e3, e3-e7, e7-e6, crossing in the middle); three struts; the twisted reading "fits the variable axes mechanics".
- **Algebra (executed, Cayley-Dickson, controls included):** the four units e2, e3, e6, e7 XOR to 0, so any loop through them is a scalar ±1, but **the sign depends on the bracketing for every cyclic order** (all four triples have associator norm 2, none is a Fano line). So the equatorial square is twisted (holonomy −1) in either drawing; controls inside quaternion triples are bracketing-independent. The algebra does not tell the yellow loop from the red one: it says the square itself is the twist.
- **Struts:** the pairs e2-e6 and e3-e7 differ by 4, i.e. by SIGN (x ↔ x⊕4); the same holds for the polar pair (e0, e4) and (e1, e5). The struts are the SIGN-partner pairs. This is the cube's structure, not a data result.
- **Network data (2,000 label shuffles):** twisted/flat density 0.978 (null 1.001 ± 0.059, p = 0.70: no preference); strut pairs denser than the other twelve, 1.14 vs null 1.00 ± 0.10, p = 0.077 (suggestive, not significant); circulation of the one-way definition edges: flat −0.049 (z = −1.66, p = 0.09), twisted +0.071 (z = +1.45, p = 0.14). Nothing reaches 0.05. The data neither confirm nor exclude the twist; 677 edges among the four clusters.
