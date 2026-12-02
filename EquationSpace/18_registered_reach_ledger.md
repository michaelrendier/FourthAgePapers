# EquationSpace test 10: REGISTERED before the run (2026-12-02). Code `reach_ledger.py`; results `19_results_reach_ledger.md`

*Claude Sonnet 5.5, with the author. Registered BEFORE any row of `PtolemyDesktop/Archimedes/CANONICAL_MATHS.md` is parsed or classified. Vocabulary (author, 2026-11-19): **emergent** = derivable (a checked derivation), **constructed** = found in / placed (expressible, no derivation).*

**Task (author, 2026-12-02):** from Ĥ_RB, derive every equation in the Archimedes folder of PtolemyDesktop, including the fractals, as a hypercomplex nodal graph (a tree with connecting edges); "reassess the work with this context" (the Gamma function, F = ma as the Hamilton flow of the scalar energy, σ-output table, constants as axes).

## What is read
(a) the **503** rows of `CANONICAL_MATHS.md` (name | sympy-parseable expression | jurisdiction; tiers foundations / physics / engineering; 40 domains); (b) the **65** named Python formula functions and the **6,268** Ultra Fractal formulas with a loop section, already placed as ASS-words by test 5 (`catalog/*.csv`, `sedenion_locations.csv`): these are NOT re-derived here, their status stays CONSTRUCTED unless a row of (a) is the same equation.

## The dial grammar (fixed now)
Generators (G1 of test 5, exact): ADD = D (translation), SCALE = θ = xD (dilation; θ = i·xp, the Red term), SIGN = P (reflection). Octonion-half address of a signature: e_k, k = XOR of the indices ADD = 1, SCALE = 2, SIGN = 4 over the generators the row is covariant under (reachable indices 0…7, test 6). Ĥ_RB's own pieces available as derivation sources: the dilation/boost flow of R̂ = xp (F2), the Hamilton flow of the scalar energy G(xπ + π²/2 + ℘(x)) (x″ = G²(x − ℘′)), the Mellin pairing Γ(s) between the ADD and the SCALE eigenbases and the SIGN phase e^(iπs/2) (wiki 148), the prime sum / Euler product / ζ functional equation (wiki 148, 150).

**Reach levels, assigned per row by these rules only:**
- **L0 EXPRESSIBLE.** The row parses and every primitive is in {+, ×, powers, exp, log, trig/hyperbolic, sqrt, Abs, rational constants, symbols, Integral, Sum}. (Non-discriminating by EQ4; recorded as the floor.)
- **L1 COVARIANT.** Computed on the parsed relation lhs − rhs: **SCALE-covariant** iff a weight vector w ∈ ℤ^k (k = number of symbols), w ≠ 0, makes every monomial of the numerator/denominator expansion carry one weighted degree (quasi-homogeneity; for rows with exp/trig/log of a symbol, the argument must have weight 0); **ADD-covariant in v** iff the relation is unchanged by v → v + h (exact symbolic) for a symbol v; **SIGN-covariant in v** iff the relation is unchanged by v → −v. Covariance is a necessary mark of reach by that generator, NOT a derivation.
- **L2 WITNESSED.** The row's expression is symbolically equal (sympy difference zero, same symbol names, up to rearrangement) to an equation produced by an **executed derivation** in the witness list `WITNESSES` of `reach_ledger.py`, each carrying its own residual check. Only L2 rows count as REACHED (emergent).
- **L3 PLACED.** Everything else, with ONE reason class from: `engineering-empirical` (jurisdiction `engineering`: "standardised, safety-factored or empirical" by the table's own definition), `numerical-scheme`, `statistical-ensemble`, `needs-field-space` (qft, continuum, gr), `definition/identity` (pure), `empirical-constant`, `other-physics`.

## Predictions (asked before the run)
| | prediction | would be false if |
|---|---|---|
| LG1 | ≥ 90 % of the 503 rows parse with all primitives in the L0 list | fewer parse |
| LG2 | between 40 % and 80 % of parsed rows are SCALE-covariant (quasi-homogeneous) | outside that range |
| LG3 | REACHED (L2) rows are ≤ 15 % of 503, and **0 of the `engineering` rows** | more, or any engineering row |
| LG4 | the covariance signature does NOT separate the jurisdictions: the share of SCALE-covariant rows differs by < 15 points between `classical` and `relativistic` | larger difference |
| LG5 | **control:** replacing the witness source (Ĥ_RB's flows) by a generic Hamiltonian ½π² + V(x) for an arbitrary V reaches the same L2 rows that use only Newton / Hamilton / dilation; the rows that need the Gamma/prime pieces are the only ones that depend on Ĥ_RB's own structure | the control reaches fewer or more |
| LG6 | the σ = 0 → σ > 0 "selection" (wiki 19 §5: at σ = 0 no prime is distinguished) is measured by the participation ratio N_eff(σ) = (Σ p^(−σ))² / Σ p^(−2σ) over N = 20 primes: N_eff(0) = 20, N_eff(σ) falls monotonically to 1, with N_eff(1) between 5 and 12 | any of the three |
| LG7 | the Mellin–Barnes inversion e^(−x) = (1/2πi) ∫ Γ(s) x^(−s) ds holds numerically (Γ is the ADD↔SCALE interface) and x → ix acts on the SCALE eigenfunction x^s by e^(iπ s/2), so the quarter turn squares to the parity P (the SIGN reconciliation left open in the 2026-11-20 update) | the inversion fails or Q² ≠ P on x^s |

## What this test does not claim
No equation is derived by the covariance marks. "Derive every equation" is not claimed as achievable: the ledger reports how many rows reach L2 by an executed derivation and why the rest do not.
