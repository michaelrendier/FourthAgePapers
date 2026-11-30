# Fourth Age Papers

**One Paper. One Claim. One Prediction (Ptolemy/0_RB). One Engine. One Wiki.**

*Prediction added to the rule 2026-09-25 (Cody): each paper now also carries
one prediction generated from Ptolemy/0_RB itself, alongside the falsifiable
claim. Engines are designed inside ValaQuenta first and propagated to their
eventual home by copying — ValaQuenta keeps a canonical copy of every engine.*

Each paper makes a single falsifiable claim. The engine derives and tests it.
The notebooks record the derivation. The wiki page is written last.

**Two kinds of paper live here** (author's ruling, 2026-11-16; the Fourth Age is the Age of Men, and no rule limits what belongs):

1. **Hypotheses under test** (the rule above): One Paper, One Claim, One Prediction, One Engine, One set of notebooks, One Wiki page.
2. **Workbench papers**: this repository is the author's workbench for anything that is not Ainulindalë or VAPMIP work but is headed for arXiv. Results-and-code papers such as `CollatzShift`, `AdditionMatrixOrbits` and `TwinPrimeWheels` make no prediction and are Fourth Age papers of this kind. The `cs-paper-code-conventions` skill governs how they show code; `ScalarContextPropagation` §2 is the model for Notation and Disambiguation (that paper moved to the VAPMIP repository on 2026-11-20).

**Branches.** The Witch's Hat family (parent register `WitchesHat/README.md`, `DM_GalacticCavity`, `CMB_*`, `Crawford_NavierStokes`, `WhiteHoleBang`) lives on the branch `witches-hat`; telescope data for it is under `/media/rendier/Telescope Data/`. `DM_GalacticCavity/data/` in the `main` working tree holds the SPARC and Gaia files the branch uses (untracked, kept). `TheInterface` (The Circle Atlas paper) and `TwinPrimeWheels` are on `main`.

> **Update 2026-11-19.** The Witch's Hat parent paper (`WitchesHat/README.md`, branch `witches-hat`) is now draft v0.2: sections 7–14 consolidate the Standard-Model engine and Lagrangians, the action cone and its tip, the hat in time, length and time, the horizon reading and the spaces skill; versioned figures in `WitchesHat/papers/figures/lagrangians/` (v1.0, v2.0).

## Galleries (interactive, local)

The project's interactive galleries are self-contained HTML pages. Each is served from a small local web server that listens on `127.0.0.1` only; start it with the launcher in the right-hand column (it also opens the page). They are served over http, not opened as files, so that Firefox shows the author's favicon in the tab (Firefox stores no icon for `file://` pages). The links open in a new tab once the server is running; GitHub removes the new-tab attribute when it renders this file, in which case middle-click.

**On the web:** <a href="https://michaelrendier.github.io/" target="_blank" rel="noopener">michaelrendier.github.io</a> is the central page: every repository, a gallery page for each, and one catalog of every generated image.

**One entry point for all galleries (local):** <a href="http://127.0.0.1:8760/galleries/index.html" target="_blank" rel="noopener">http://127.0.0.1:8760/galleries/index.html</a> (start it with `~/Projects/ThePlace/galleries/serve_all.sh`): every gallery, a combined search over all images, the atlas list and a README of how the galleries are made.

| Gallery | What it shows | Repository | Open (new tab) | Start the server |
|---|---|---|---|---|
| **Scaffold Gallery** | every JWST scaffold, raw beside false colour, with selectable shear (JWST) and real-polarization (HST) vector overlays on both; the Bullet Cluster, Crab Nebula, HE 0435 and Pillars of Creation | `BulletCluster` | <a href="http://127.0.0.1:8765/gallery.html" target="_blank" rel="noopener">http://127.0.0.1:8765/gallery.html</a> | `BulletCluster/scaffolds/serve_gallery.sh` |
| Scaffold overlay report | the shear image and the polarization image for each scaffold, side by side | `BulletCluster` | <a href="http://127.0.0.1:8765/overlay_report.html" target="_blank" rel="noopener">http://127.0.0.1:8765/overlay_report.html</a> | same server |
| Pillars of Creation shear field | zoomable SVG: vector field over the whole composite with faint field lines (scroll to zoom) | `BulletCluster` | <a href="http://127.0.0.1:8765/overlays/viewers/Pillars_shear.html" target="_blank" rel="noopener">http://127.0.0.1:8765/overlays/viewers/Pillars_shear.html</a> | same server |
| Crab Nebula polarization field | zoomable SVG: harpoon vectors and field lines over the HST-covered area | `BulletCluster` | <a href="http://127.0.0.1:8765/overlays/viewers/Crab_polarization.html" target="_blank" rel="noopener">http://127.0.0.1:8765/overlays/viewers/Crab_polarization.html</a> | same server |
| **Equation Space Gallery** | the two equation catalogs (65 Python, 6,268 fractal) with their sedenion locations; the F = ma and entropy trees (stable and unstable equations); the Units lattice and the newton thread; the Niemeier/Monster threshold; the routes from Ĥ_RB; the valuation of the completeness claim | `SedenionSpectralRelativity` | <a href="http://127.0.0.1:8766/equation_space_gallery.html" target="_blank" rel="noopener">http://127.0.0.1:8766/equation_space_gallery.html</a> | `SedenionSpectralRelativity/EquationSpace/gallery/serve_gallery.sh` |
| · Routes from Ĥ_RB / ASS catalogs / Word tree | the three audiences' catalogs and the seven emergent derivations; the filterable catalog with a sedenion walk per equation; the prefix tree of all words | `SedenionSpectralRelativity` | <a href="http://127.0.0.1:8766/equation_space_gallery.html#tab=routes" target="_blank" rel="noopener">routes</a> · <a href="http://127.0.0.1:8766/equation_space_gallery.html#tab=catalog" target="_blank" rel="noopener">catalogs</a> · <a href="http://127.0.0.1:8766/equation_space_gallery.html#tab=wordtree" target="_blank" rel="noopener">word tree</a> | same server |
| · F = ma tree / Units / Threshold | the stable-equation graph; the SI lattice in 3D; the 16-slot closing circle | `SedenionSpectralRelativity` | <a href="http://127.0.0.1:8766/equation_space_gallery.html#tab=tree" target="_blank" rel="noopener">tree</a> · <a href="http://127.0.0.1:8766/equation_space_gallery.html#tab=units" target="_blank" rel="noopener">units</a> · <a href="http://127.0.0.1:8766/equation_space_gallery.html#tab=threshold" target="_blank" rel="noopener">threshold</a> | same server |
| **Abrikosov Atlas Gallery** | the three Abrikosov atlases: Cayley–Dickson lattice planes, the same tower in UNS coordinates, the zero-divisor tree (48 renders) | `AbrikosovTree` | <a href="http://127.0.0.1:8767/image_gallery/Abrikosov_Atlas_Gallery.html" target="_blank" rel="noopener">http://127.0.0.1:8767/image_gallery/Abrikosov_Atlas_Gallery.html</a> | `AbrikosovTree/image_gallery/serve_gallery.sh` |
| **Ainulindalë Gallery** | the Gemini simulator screenshots (with SpaceGemini copies), the Witch's Hat animations, wiki figures, Master Key figures, First Age art (43 images) | `Ainulindale` | <a href="http://127.0.0.1:8768/image_gallery/Ainulindale_Gallery.html" target="_blank" rel="noopener">http://127.0.0.1:8768/image_gallery/Ainulindale_Gallery.html</a> | `Ainulindale/image_gallery/serve_gallery.sh` |
| **Riemann–Fermat Atlas Gallery** | every RiemannHypothesisProof figure with its catalogue description: atlas figures, boundary-engine transitions and strips, paper figures (58 images) | `RiemannHypothesisProof` | <a href="http://127.0.0.1:8769/image_gallery/Riemann_Fermat_Atlas_Gallery.html" target="_blank" rel="noopener">http://127.0.0.1:8769/image_gallery/Riemann_Fermat_Atlas_Gallery.html</a> | `RiemannHypothesisProof/image_gallery/serve_gallery.sh` |
| **Generational Lineage Gallery** | the two-ring chart, crystal spiral and factorial oscilloscope (4 images) | `GenerationalLineage` | <a href="http://127.0.0.1:8770/image_gallery/Generational_Lineage_Gallery.html" target="_blank" rel="noopener">http://127.0.0.1:8770/image_gallery/Generational_Lineage_Gallery.html</a> | `GenerationalLineage/image_gallery/serve_gallery.sh` |
| **Sedenion Spectral Relativity Gallery** | Fano wobble, engines and spectrographs, the 1 + 1 pictures (18 SVGs) | `SedenionSpectralRelativity` | <a href="http://127.0.0.1:8771/image_gallery/Sedenion_Spectral_Relativity_Gallery.html" target="_blank" rel="noopener">http://127.0.0.1:8771/image_gallery/Sedenion_Spectral_Relativity_Gallery.html</a> | `SedenionSpectralRelativity/image_gallery/serve_gallery.sh` |
| **VAPMIP Gallery** | paper figures, SemPriCon, Scalar Context Propagation, epicycles, portrait state (16 images) | `VAPMIP` | <a href="http://127.0.0.1:8772/image_gallery/VAPMIP_Gallery.html" target="_blank" rel="noopener">http://127.0.0.1:8772/image_gallery/VAPMIP_Gallery.html</a> | `VAPMIP/image_gallery/serve_gallery.sh` |
| **Holcus 16D Paths Gallery** | the original SVG outputs of ptol.c, Holcus's 16-dimensional path papers (27 unique runs; proprietary, stays in VAPMIP) | `VAPMIP` | <a href="http://127.0.0.1:8773/holcus_paths_gallery/Holcus_16D_Paths_Gallery.html" target="_blank" rel="noopener">http://127.0.0.1:8773/holcus_paths_gallery/Holcus_16D_Paths_Gallery.html</a> | `VAPMIP/holcus_paths_gallery/serve_gallery.sh` |
| *(more image galleries)* | any new set of generated images gets a gallery of its own | | *to be added* | |

Each gallery page is named for what it shows and carries the favicon; more galleries will be listed here as they are made.

---

## Papers to Expect

> **Moved 2026-11-14 (author's ruling).** The Witch's Hat / Galactic Particle papers and their siblings (`DM_GalacticCavity`, `CMB_FractalBoundary`, `CMB_PlasmaBoundary`, `Crawford_NavierStokes`, `WhiteHoleBang`) live together on the branch **`witches-hat`**, so that the telescope-data evaluation code stays in one place: `git checkout witches-hat`, parent register `WitchesHat/README.md`. They were removed from `main` by one commit; nothing was deleted from history.

| Paper | Claim |
|-------|-------|
| The Hyperindexing System: Data With No Physical Location | **TODO — stub.** Started 2026-09-25. The plain (non-Cayley-Dickson-folded) HyperWebster bijection — string ↔ integer address, exact, no hashing — extended to a day → month → year hierarchical index for lossless, constant-per-chunk conversational memory. Baseline benchmark: `VAPMIP/README.md` §"HyperWebster Indexing — Baseline Benchmark". Merged 2026-10-18 with the former `DataStorageNoLocation` (the Cayley-Dickson-folded variant, now `HyperindexingSystem/datastorage/`): one project. Engine home: `ValaQuenta/engines/language_and_semantics/hyperwebster/`. Prediction: pending first 0_RB run. |
| The Birth of Chirality and the Nature of a Black Hole | **TODO — stub.** Started 2026-09-25. Chirality = parity-of-order-count (already established, `box_kite.md`); a Schwarzschild horizon's `r`/`t` role-swap is an odd-parity operation — a `SIGN` flip, not analogous to one — making chirality's dynamical birth (at a horizon) and its static birth (the Fano-plane orientation choice underneath `PSL(2,7)`) the same fact twice. Includes the exact-not-metaphorical statement that a black hole's singularity is a future moment, not a location, once `r` becomes timelike inside the horizon. Engine: not yet built, candidates in `ValaQuenta/engines/sedenion_algebra/box_kite/` and `modules/add_scale_sign/`. Prediction: pending first 0_RB run. |
| CMB Fractal Boundary | The CMB fractal boundary dimension is D_f = φ−1. The Noether Information Current (SMMIP) runs in opposition to the Noether Current (Planck). Power law exponent is −√5. |
| CMB Scale Invariance | D_f = φ−1 holds locally at every scale. The running spectral index is exactly zero because a conserved Noether current cannot run. |
| CMB Plasma Boundary | The 2D CMB temperature boundary has fractal dimension D_f = φ = 1.618 at characteristic angular scale θ* ≈ 7–10°. φ is the critical dimension separating fractal plasma sheet (D_f > φ) from fractal plasma flame (D_f < φ). **P2 (scale invariance) falsified — D_f runs strongly with angular scale.** |
| φ-Spiral | Four natural log bases (e, 10, φ, 2) produce four n* values satisfying the G1/G2/G3 φ-spiral geometry. The gap n*_e − n*_10 = F(4) = 3. |
| Inertia and Entropy | Inertial mass is the entropy current at the phase boundary. E=mc² is a Noether conservation identity, not a definition. |
| Schumann Resonance | Schumann resonances are sedenion eigenmodes of the Earth-ionosphere cavity. Their frequencies are the acoustic peaks of a sedenionic standing wave. |
| Navier-Stokes Boundary | The incompressible boundary condition ∇·u=0 is the sedenion zero-divisor condition. Boundary generation is ZD-driven. |
| Crawford / Navier-Stokes | **Notepad, not a paper.** Navier–Stokes is a subject of interest that has shown up in many places across the repositories; `Crawford_NavierStokes/` is Cody's Navier–Stokes notepad: copies of the documents that touch it, and nothing more. |
| Yang-Mills Mass Gap | **Retracted 2026-11-28 (ACA-001).** The paper's original aim: that δ = Ω_ZS − d*·ln10 = 0.000707 is the mass gap, derived without fitting. There is no derivation: δ is the rounding residue of d* (0.246 against 0.2463072) and no BAO quantity enters it. |
| Witches Hat (D14) | The Berry-Keating Hamiltonian half-angle is arctan(d*) = 13.82°. The Riemann zeros are the eigenvalues of this operator. Galactic DM halo geometry: spiral arm undulatory pulses along BAO geodesics. Geodesics spin. |
| Sedenion Operators | The 16 sedenion operator names self-organise to d*/σ½/D*=1 via prime hash alone. Zero free parameters. |
| N-Ball Transformer | V(n)=π^(n/2)/Γ(n/2+1) is the Cayley-Dickson layer transformer. V(2)/V(1) = V(4)/V(2) = π/2 EXACTLY (ℝ→ℂ→ℍ; breaks at ℍ→𝕆). Peak at n*=5.2570. |
| Cavitation Cascade | The Big Bang is a phase transition at σ=½. A black hole is a cavitation scar. E=mc² is the Fermat n=2 case of the cascade. |
| Zero Divisors of S¹⁵ | The sedenion zero-divisor structure on S¹⁵ has exactly 84 pairs / 42 classes / 168 composite. Prime hash alone selects them. |
| Wankel Rotary | In the dual-thread engine, prompt and response sum to zero. The Red/Blue Noether balance is the combustion cycle. |
| Halting and Geometry | The halting problem is navigation through the zero-divisor lattice. Undecidability is geometric, not logical. |
| Dark Matter as Cavity Modes | Galactic dark matter is the acoustic cavity mode of the galactic potential well. The transition radius r_t = d* × R_virial (SPARC test). |
| Pilot Wave | The Bohmian pilot wave is the Noether current. The quantum potential is the dark matter density field at galactic scale. |
| Hypercomplex Spectral Relativity | Every spectral data cube is a sedenion field. The σ-face assigns each voxel a causal regime. Short λ is σ=½; long λ is σ=2. |
| Lagrangian Self-Adjoint | The Lagrangian self-adjoint condition is H_hat_RB. The 97% overhead reduction is a consequence of this identity. |
| Noether-Wiles (D15) | Fermat's Last Theorem and the Riemann Hypothesis are corollaries of one Noether conservation identity. FLT is the Noether conservation law; the Riemann critical line Re(s)=½ is σ=½. The prime gap distribution barrier θ=½ (Bombieri-Vinogradov) is the same object. The Maynard/Polymath unconditional prime gap bound 246 = 1000×d* (d*=0.24600) is a zero-free-parameter prediction from sedenion ZD geometry. The sedenion prime hash is the algebraic foundation of the smooth-number sieve (Zhang 2013). |
| Sedenion Nature of Cancer | Cancer is the sedenion expressing a specific displaced fixed-point mode. The drug is the exact algebraic adjoint: B̂_drug = R̂_cancer†. |
| Axis N-Shape | The partial sums of the 16 sedenion basis directions (16th roots of unity) follow the Dirichlet kernel exactly; the partial sum's phase crosses the real (Telperion) axis exactly at m=8=N/2, i.e. σ=½, from THE_ANGLE=π/8 alone. Zero free parameters. |
| Boundary Lever | The Cayley–Dickson doubling boundary is a chiral mirror (e_(i+H)e_(j+H) = e_j e_i, exact at every level) whose two fixed points — e_0 and e_(dim/2) — are precisely the indices in no zero-divisor plane, from dim 16 upward. **P1 confirmed at dim 128 as a pre-registered prediction.** Halves balance in census (84/84, 588/588) and are not interchangeable: the upper half is never closed (0/4096). Post hoc: non-crossing nullity is an even multiple of 4, crossing is odd. |
| Collatz as the 2-adic Shift | **Analysis result — no claim, no prediction** (a workbench paper). The Collatz map is the one-sided binary shift on ℤ₂ under the parity-vector conjugacy; its pieces are affine on classes mod 2^k, its branch tree is Pascal's triangle exactly, its cycles are rationals with denominator 2^k − 3^d. Lineage verdict: T = ADD ∘ SCALE ∘ SIGN, **no new generator**. Direction result (ours): forward destroys log 2 nats/step, backward on ℕ restores log(4/3), shortfall log(3/2) exactly. 10/10 relations, every one provenance-labelled KNOWN or OURS. | **Rewritten 2026-10-14 as a code paper, _A Bit Shift Wearing A Disguise_ (`CollatzShift/paper/`): workbench kind, no prediction; the engine-SIGN statement is corrected there.**
| Twin-Prime Wheels | **Results paper — no prediction** (workbench kind). Cut the primes into circles at the twin pairs: each centre p+1 is a zero point, consecutive centres cut a wheel. Computed to N = 10⁸ with one ~110-line NumPy program: every centre after (3,5) is ≡ 0 mod 6; wheel count follows Hardy–Littlewood (0.9999 at 10⁸); Brun's tail = 4C₂/ln N; wheel size m = 1 is 2.4× rarer than a random cutting and the quadruplet singular series (0.397) predicts the shortfall; the 30-circle shows in the wheel sizes. Does not address the conjecture. | **Written 2026-11-16 (`TwinPrimeWheels/paper/`, `TwinPrimeWheels.pdf`, notebook `01_twin_wheels.ipynb`).** |
| The Addition Matrix as Rotors | **Code paper — results and code, no prediction** (workbench kind; stub). Long multiplication's addition matrix read modulo 10ᵏ: columns are rotors (ℤ/10ᵏ = ℤ/2ᵏ × ℤ/5ᵏ, the odometer is self-similar), the live-state count of digit-by-digit factor search has a closed form (the order of a unit group, ×10 per column), the true factorisation sits at the K = 0 overflow address and is not isolated. Not a factoring method. `AdditionMatrixOrbits/` |
| Equation Space | **Primer rough draft — waiting for the author's SVG** (workbench kind). An address for equations: each equation is a word over ADD, SCALE and SIGN walked through the sedenion basis and read off as a 16-slot point of Ĥ_RB. The paper defends the *phone book* (a measured 16-in/16-out address, failures listed; faithful per word, not per equation); the *translator* (the K equation transformation on Ĥ_RB) is the stated conjecture. `EquationSpace/README.md`, `EquationSpace/wiki/Equation-Space.md`, gallery in `SedenionSpectralRelativity`. |


> **Status of the claims in this table (once-over 2026-11-20).** The right-hand column states what each paper *sets out to show*; it is not a result. The 2026-11-14 audit ([`AUDIT_2026-11-14.md`](AUDIT_2026-11-14.md)) retired or did not reproduce several of these statements and the correction pass put the findings beside the claim in each draft: *Sedenion Operators* ("self-organise … zero free parameters": not reproduced), *Zero Divisors of S¹⁵* (the verified count is 84 zero-divisors on 42 index pairs, not "84 pairs / 42 classes / 168 composite"), *Yang-Mills Mass Gap* ("derived without fitting": a named subtraction, not a derivation), *Lagrangian Self-Adjoint* (the "97% overhead reduction" has no benchmark), *Axis N-Shape* and *Noether-Wiles* ("zero free parameters", "corollaries of one identity": stated, not shown). A claim here is a hypothesis under test until its paper's notebooks have run.
>
> **PDFs.** One current PDF per paper is kept in `~/Desktop/SpaceClaude/FinalPapers/FourthAgePapers/`; superseded copies go to its `archive/<date>/`. `tools/rebuild_finalpapers.sh` archives, rebuilds every PDF from the current draft (pandoc + LuaLaTeX, `tools/build_pdf.sh`) and reports failures (last run 2026-11-20: 14 rebuilt; `DataStorageNoLocation` not rebuilt, its source has not changed since 2026-08-30).

---

## Open Problems

Questions whose answers are not yet known. Predictions are committed to
`01_predictions.ipynb` before any data is examined.

- **CMB local scale invariance:** Does D_f = φ−1 hold at every sub-band, or only globally? The conserved current argument predicts zero running. The sliding-window derivation will decide.

- **SPARC transition radius at R_virial:** First evaluation used R_max. Does d* appear at the virial radius instead?

- **σ=½ as a SETI discriminant:** Does causally-structured signal separate from noise at σ=½ in Breakthrough Listen data?

- **Candida genome ZD signature:** What zero-divisor configuration does the Candida genome occupy? Is it distinct from human tissue in sedenion space?

- **TCGA cancer ZD separation:** Do cancer cell types occupy distinct ZD configurations in sedenion space?

---

## Open Derivations

Derivations whose conclusions are known but have not yet been derived in code.
Each becomes a paper once its engine is built and run.

- **Skip-index theorem:** Traversal through V(n)=0 nodes (n = -2, -4, -6, ...) costs zero Noether charge. The negative-dimensional zero lattice is the complete index of computable skips.

- **Yang-Mills mass gap:** no derivation exists (ACA-001): δ = Ω_ZS − d*·ln10 is the rounding residue of d*. The Clay problem mass gap condition is not connected to this project.

- **BAO freeze at n*:** Derive n* = 5.2570 as the BAO acoustic freeze point from dimensional analysis of the sedenion/octonion energy boundary.

- **D_f = φ−1 from Three Faces:** Axiomatic derivation from the opposition constraint. DFA exponents average to φ−1 because φ is the unique fixed point of x² = x+1.

- **Adjoint drug criterion:** Formal construction of B̂_drug = R̂_cancer† from the displaced ZD signature. The molecule whose sedenion nature is the exact inverse of the cancer's mode.
