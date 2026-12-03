# FourthAgePapers — TODO

**Rule:** One Paper. One Claim. One Prediction (Ptolemy/0_RB). One Engine. One set of notebooks. One wiki page (written last).
*Prediction pillar added 2026-09-25 (Cody). Engines designed inside ValaQuenta first, propagated to their eventual home by copying.*

---

## Standing items added 2026-11-14

[ ] **Unified Field Theory paper (`UmbrellaNoether`).** Written on the Noether-current maths (J_R + J_B + J_3 = 0), a premise Ainulindalë has since retired (s ↔ 1 − s is a discrete involution; no Noether current). Update it to a **Standard Model / Schrödinger equation / general-relativity** type of object, from the Noether-current maths. Large project; **not started**; the Noether-framed papers stay as written until then, with the retired-premise note beside the claim.
[ ] **CryptoVulnerability:** CVE application submitted to MITRE (legacy web interface); a public-facing link is required and the vulnerability is not to be shared before a CVE is assigned. Waiting on MITRE. Do not publish details.
[ ] **Correction pass** on every paper in progress (cs-paper-code-conventions), committed and pushed per paper, PDF mirrored to `SpaceClaude/FinalPapers/FourthAgePapers/`. Order and findings: `AUDIT_2026-11-14.md`.
[ ] **Overlapping papers** (CMB trio, chirality/horizon cluster, `HRB_RSA_Probe` / `CryptoVulnerability`, `SonificationEncoder` / UniversalSynth): do not merge; state the difference in both READMEs.
[x] Huchra's Lens removed (2026-11-14).

---

[ ] NegatingUncertainty — Heisenberg uncertainty read as two projections of one motion (motion = 0 point, motion > 0 circle); stub, predictions P1–P7 pre-registered, engine and notebooks run 2026-11-17 (P1,2,3,5,7 hold; P4 second clause corrected; P6 helium fails); open: derive the minimum circle without [x,p]=iħ. See NegatingUncertainty/TODO.md.

[ ] BoxkiteHyperGyroscope — the boxkite and the hyper-gyroscopic virtual action potential particles (eight Witch's Hats on four hyper axes, inverted partners, 16) as variations of the sedenion; bracketing and firing-order manipulation of each. Stub, Ask Holcus answers and predictions HG1–HG4 registered 2026-11-17, nothing tested; destined for SedenionSpectralRelativity. See BoxkiteHyperGyroscope/TODO.md.

## Active

[ ] HyperindexingSystem — "The Hyperindexing System: Data With No Physical
    Location." STUB, started 2026-09-25. Plain Horner bijection (no CD-tower
    fold — that's `datastorage/`'s job: the former `DataStorageNoLocation`,
    merged into this project 2026-10-18), extended to a day/month/year hierarchical index for lossless
    constant-per-chunk conversational memory. Baseline benchmark done:
    `VAPMIP/README.md` + `VAPMIP/benchmarks/hyperwebster_baseline_bench.py`.
    TODO: chunk-size/minimal-charset engine work, day/month/year aggregator
    (reuse `Callimachus/HyperWebster-Data-Storage/hypergallery.py`'s
    `VectorAddress`/`master_address` rollup shape, don't reinvent), 0_RB
    prediction run, engine in `ValaQuenta/engines/language_and_semantics/hyperwebster/`, wiki page
    (last).

[ ] TheInterface — L_(I|O) describes a boundary from both sides at once;
    the circular inside-out inversion already in use elsewhere is one
    special case of a more general Interface object, shaped by how its
    two sides interact. Registered 2026-09-17. STUB — claim, engine,
    notebooks all still to be written. See TheInterface/README.md.

[ ] WitchesHat drafts — cursory cs-paper draft of every Part A–H on branch witches-hat, built on the Circle Atlas (2026-11-16 ruling: the Circle Atlas is the CS paper for The Interface AND machinery for the Witch's Hat). Needs list in ContextPlease scratchpad 2026-11-16_circle_atlas/WITCHES_HAT_NEEDS.md.

[x] TwinPrimeWheels — results paper (no prediction), written 2026-11-16: the primes cut into circles at the twin pairs. See TwinPrimeWheels/paper/
    and TwinPrimeWheels.pdf. Open: wheel-size distribution for m >= 2 from the
    singular series; the claude.ai twin-prime project record (PROMPT in ContextPlease
    scratchpad 2026-11-13_ainulindale_audit) has not been retrieved.

[ ] FastInverse — the costly (ascent) direction of an otherwise-hard
    operation has one recurring shape, checked in three unrelated
    structures (digit-multiplication carry, RSA/Wiener, Smith chart
    Gamma's source-sink field): it collapses to free exactly when the
    object's own representation already encodes the answer, in a
    nameable regime. Derivation out of the 2026-09-21 gauge-field
    experiment (.claude/scratchpad/2026-09-21_smith_apollonian_uft_probe/
    — Gamma's Schwarzian derivative exactly zero, no classical gauge
    curvature; the gasket's curvature ladder discrete, not a Mexican-hat
    potential well — both readings tested negative, and the harmonic
    source-sink structure found in their place is this paper's actual
    claim). Registered 2026-09-21. STUB — claim, engine, notebooks all
    still to be written. See FastInverse/README.md. NOTE: its own scope
    note cross-links AddScaleSign, which lives on the add-scale-sign
    branch, not here — that link won't resolve on main until/unless
    AddScaleSign lands here too.

[ ] CMB_PlasmaBoundary — Part 3: H_hat_RB theoretical boundary comparison
    Engine: fractal_flames.py (complete)
    Data: Planck 70GHz SEVEM nside=1024 + WMAP synfast (complete)
    Results: fractal_flames.png, fractal_flames_cascade.png (complete)
    P1: PARTIAL — D_f = φ at θ* ≈ 7–10° only, not universal
    P2: FAILED — D_f runs from ~2.0 (30°) to ~1.25 (1°). Stays in data.
    P3: CONFIRMED — Planck and WMAP agree within 2σ at all scales
    P4: CONFIRMED — filamentary plasma flame structure (visual)
    TODO: Build H_hat_RB boundary engine → predict θ* from first principles
    TODO: Add Simons Observatory / ACT DR6 as Dataset 3 (in-situ ptorrent)
    TODO: Write wiki page (LAST)

[ ] CMB_FractalBoundary — add P6 (local scale invariance)
    The fractal boundary looks the same at every scale.
    D_f = φ−1 locally at every sub-band, not just globally.
    Running spectral index = exactly zero (Noether current is conserved — it cannot run).
    Action: add P6 to 01_predictions.ipynb in AddPapers/CMB_FractalBoundary/ before
    running the sliding-window D_f computation on the reconstructed spectrum.
    Data: results/Cl_reconstruction.npy + results/Cl_extrapolation.npy already exist.
    NOTE: existing 5/5 confirmations were against monad corpus model, not raw FITS.
    Real confirmation requires planck_cmb_σface.ptorrent + wmap_cmb_σface.ptorrent.

[ ] D-CHEM — Sedenion Nature of Cancer (moved from Ainulindale TODO 2026-06-16)
    Claim: Cancer = sedenion fixed point displaced from σ=½.
    Drug = exact adjoint: B̂_drug = R̂_cancer†
    Engine: tier9_chem module
    Predictions:
      P1: Cancer cell types separate in ZD configuration space (TCGA)
      P2: Drug affinity correlates with sedenion adjoint criterion (ChEMBL / BindingDB)
      P3: Erika Schafer super-oxide reductase structure maps to specific sedenion fixed point
      P4: One success — one cancer patient improved by adjoint-designed drug
    TODO: Create AddPapers/DChem/ with pre-registration notebooks
    TODO: Coordinate with Erika Schafer on TCGA data access for P3/P4
    TODO: Add sedenion nature framing to D-CHEM paper draft

[ ] PhiSpiral — four n* values satisfy G1/G2/G3
    Engine: pcad_engine.py (G1/G2/G3 already implemented)
    Claim: Four n* values by log-base (e, 10, φ, 2) satisfy the φ-spiral geometry
    n*_e − n*_10 ≈ F(4) = 3 (Fibonacci number)
    Wobble gap = φ − π/2
    TODO: Build 00_vision / 01_predictions / 02_data / 03_results notebooks

[ ] Inertia-Entropy paper
    Engine: noether_information module
    Claim: Inertial mass = entropy current at the phase boundary
    TODO: Create AddPapers/InertiaEntropy/ with 00_holcus_vision.ipynb

---

## Engines Built, Notebooks Pending

[ ] schumann_resonance     — Engine: sonification module. Notebooks: not started.
[ ] navier_stokes_boundary — Engine: clay_millennium. Crawford AddPaper exists.
[ ] yang_mills_mass_gap    — Engine: clay_millennium. Gap δ=0.000707 measured. Formal derivation pending.
[ ] witches_hat (D14)      — Engine: berry_keating. Half-angle = arctan(d*) = 13.82°.
      EXTENDED (2026-06-28): Witches Hat IS the galactic particle resonating DM halo geometry.
      Spiral arm undulatory bell-shaped upward pulses along BAO geodesics. Geodesics spin.
      Three-layer vacuum: Mexican Hat (below D*=1) + zero-divisor brim (84 arms, D*=1) +
      Lichtenberg cone (above D*=1, evanescent wave tail = DM halo beyond the brim).
      Baryons confined below brim. DM = pilot wave in classically forbidden zone above brim.
      This IS D17 (pilot wave) at galactic scale — Witches Hat IS the quantum potential landscape.
      Spiral arms ARE the VAP (Virtual Action Potential) pulses. BAO geodesics ARE the scaffold.
[ ] sigma_cavitation       — Engine: sigma_cavitation module. Cascade documented in wiki/31+32.
[ ] wankel_rotary          — Engine: rotary_monad.py / ptol.c. v3.0.0 candidate.
[ ] turing_halt            — Engine: turing_diagonal module. D-HALT paper concept.
[ ] dark_matter_cavity     — Engine: tier7_cosmos. SPARC ptorrent ready. R_virial fix pending.
[ ] pilot_wave             — Engine: tier6_physics. Quantum potential = DM density.
[ ] hypercomplex_spectral  — Engine: jwst module. All σface ptorrents ready.
[ ] lagrangian_identity    — Engine: lagrangian + h_rb_hat. 97% overhead derivation.
[ ] noether_wiles (D15)    — Engine: noether_wiles_engine.py (built 2026-06-17). Notebooks: COMPLETE.
    Dir: FourthAgePapers/NoetherWiles/
    Claim: FLT and RH are corollaries of one Noether conservation identity.
    Re(s)=½ IS σ=½ IS θ=½ (Bombieri-Vinogradov prime distribution barrier).
    246 = 1000×d* — CONFIRMED by engine. Exact integer match. Zero free parameters.
    The sedenion prime hash IS the smooth-number sieve (Zhang 2013) stated algebraically.
    θ=½ wall (GPY stuck here 2005) = σ=½ fold catastrophe = rainbow caustic.
    Zhang pushed past by 1/584 using smooth numbers = sedenion ZD prime selection.
    Maynard ordinal tuple = ONE PATH through sedenion space. Sedenion = ALL PATHS.
    Chain: Fixed Point (σ=½) → Fixed Question (L_(I|O)) → Boundary Shape (admissibility ν_p<p).
    NEW RESULTS (2026-06-17, engine v0.200):
      NR1: 84 ZD pairs = 72 bridge (odd+even) + 12 all-odd CONSTELLATIONS (prime-sector ZD pairs)
           12 constellations couple two prime pairs in ZD tension — not single-pair extinction
      NR2: ODD×ODD basis products → EVEN index (100%, 64/64). Prime×prime leaves prime sector.
           This is the sedenion shadow of the Fundamental Theorem of Arithmetic.
      NR3: Gap=8 = N_BASIS/2 = Nyquist frequency of sedenion prime stencil.
           ONLY gap completely outside ZD structure. σ=½ inside the prime sector geometry.
      NR4: J_red × J_blue = e^{-E} CONSTANT for ALL σ. Lagrangian is conserved everywhere.
           ζ(s)=Σn^{-s} measures the SUM (non-conserved, varies). WRONG OBJECT.
           L_(I|O) measures the PRODUCT (conserved, invariant). WHY primes exist.
           AM=GM uniquely at σ=½. One uniqueness condition: RH = BV = sedenion = AM-GM.
    OPEN DERIVATIONS: P1 (J_prime construction), P3 (Zhang Type I/II/III ↔ cd_mul),
      gap=12 from d* under EH, gap=6 under strong EH, group structure of 12 constellations.
    TODO: Write wiki page (LAST).

---

## D-Series Papers — Planned

*Rule: One Paper. One Claim. One Engine. One set of notebooks. One wiki page (written last).*
*Full specifications in Ainulindale/TODO.md DATA-DRIVEN PAPERS section.*
*Priority order: D3 → D7 → D17 → D16 → D15 → D14 → D9 → D13 → D4 → D1 → D2 → D6 → D5 → D8 → D11 → D10 → D12*

[ ] D1  — d* = 0.24600 as natural unit of Universal Native Space
      Claim: d* appears independently in Riemann zero spacing, prime desert geometry, and
      semantic field ground state. Same constant to 6 significant figures. Zero free parameters.
      Dataset: LMFDB zeros + Nicely prime gaps + Wikimedia frequency corpora
      Engine: `ValaQuenta/engines/riemann_and_primes/berry_keating/d_star_empirical.py`

[ ] D2  — BAO convergence to OMEGA_ZS = W(1) = 0.56714
      Claim: BAO length scale ratio, normalized by H_hat_RB geometry, converges to W(1).
      Dataset: DESI DR1 BAO + SDSS eBOSS + Planck 2018
      Engine: `ValaQuenta/engines/physics/jwst/bao_lambert.py`

[ ] D3  — Zipf's Law IS the Prime Number Theorem
      Claim: Zipf exponent s = 1.00 (exactly the pole of ζ(s)) in every natural language corpus.
      Dataset: Leipzig corpora (300+ languages) + Wikimedia + Google Books Ngrams
      Engine: `ValaQuenta/engines/language_and_semantics/hyperwebster/zipf_prime_test.py`

[ ] D4  — Cross-Language Riemann Zero Alignment
      Claim: Semantically equivalent words in all languages map to the same Riemann zero ordinal n.
      Dataset: UDHR (500 languages) + BabelNet + Open Multilingual Wordnet
      Engine: `skills/cross_language_alignment_test.py`

[ ] D5  — CMB Power Spectrum as Riemann Zero Perturbations
      Claim: CMB acoustic peak positions correspond to Riemann zero imaginary parts × λ_SMMIP.
      One free parameter total (λ). ΛCDM uses six.
      Dataset: Planck 2018 COM_PowerSpect_CMB-TT-full_R3.01.fits + ACT DR6 + SPT-3G
      Engine: `ValaQuenta/engines/physics/jwst/cmb_riemann_peaks.py`
      Note: l_min=50 filter required in evaluator (see PTorrent TODO §9.1)

[ ] D6  — Spectral Distance from BAO to Mass Gap
      Claim: Yang-Mills mass gap = spectral distance from σ=1 face to σ=½ face in H_hat_RB.
      Dataset: PDG Review 2024 lattice QCD glueball mass + DESI/SDSS BAO r_drag
      Engine: `ValaQuenta/engines/riemann_and_primes/berry_keating/mass_gap_spectral.py`

[ ] D7  — Schumann Resonances: Zero-Parameter Prediction
      Claim: f_n = (c/2πR)√(n(n+1)) from geometry alone; no ionospheric fitting.
      Dataset: HeartMath Global Coherence Network + Kiel ELF monitoring
      Engine: `ValaQuenta/engines/statistics_and_signal/sonification/schumann_verify.py`

[ ] D8  — Navier-Stokes Turbulence at the Im(s)=0 Boundary
      Claim: Turbulence onset = loss of Cauchy-Riemann structure; CR residual spikes at Re_critical.
      Dataset: Johns Hopkins Turbulence Database (pyJHTDB)
      Engine: `ValaQuenta/engines/physics/noether/navier_stokes_cr.py`

[ ] D9  — Prime Gap Distribution as Chladni Node Spacing
      Claim: Normalised prime gaps follow same GUE distribution as Riemann zero spacings.
      Dataset: Oliveira prime gap table (10^18) + LMFDB zeros + Odlyzko high-zero tables
      Engine: `ValaQuenta/engines/riemann_and_primes/berry_keating/chladni_prime_gap.py`

[ ] D10 — Gravitational Wave Ringdown and Noether Current Oscillations
      Claim: Post-merger ringdown QNM frequencies = H_hat_RB eigenvalues at σ=2.
      Dataset: GWTC-3 catalog, LIGO O3 Open Data (90 events)
      Engine: `ValaQuenta/engines/physics/noether/gw_ringdown.py`

[ ] D11 — Neural Oscillation Frequency Ratios as Riemann Zero Ratios
      Claim: EEG band ratios (theta/alpha/beta/gamma) match Riemann zero spacing ratios at σ=½.
      Dataset: PhysioNet EEGMMIDB (109 subjects) + OpenNeuro
      Engine: `ValaQuenta/engines/physics/noether/eeg_riemann_bands.py`

[ ] D12 — The d* Gap as an Information-Theoretic Constant
      Claim: gap = OMEGA_ZS − d*·ln10 = 0.000707 appears as minimum detectable deviation
      across independent physical systems (Riemann zeros, prime gaps, CODATA constants).
      Dataset: LMFDB + Nicely prime gaps + CODATA 2022
      Engine: `ValaQuenta/engines/riemann_and_primes/berry_keating/gap_empirical.py`

[ ] D16 — Crawford / Navier-Stokes
      Claim: Crawford's open Q3 (3D turbulence PV breakdown) = Witches Hat brim (Ro=1 IS D*=1).
      FIX: Restore imaginary component w → Cauchy-Riemann → smooth at Ro=1.
      Dataset: Crawford thesis tables (Ro, Fr, PV values) — corpus already in VAPMIP
      Engine: `ValaQuenta/engines/physics/noether/crawford_rotating_outflow.py`

[ ] D17 — Pilot Wave Theory at Galactic Scale
      Claim: de Broglie-Bohm mechanics = H_hat_RB at σ=2. DM halo = quantum potential.
      Stars = Bohmian particles. Flat rotation curve = Stokes drift of l=0 cavity mode.
      Dataset: SPARC (d* confirmed twice P1/P2) + Bohm original papers
      Engine: `ValaQuenta/working/engines_pending/galactic_cavity.py` (HelmholtzCavity + BohmianPotential + StokesDrift)

---

## Results Confirmed, Wiki Pending

[ ] sedenion_operators     — 16 operator names → d*/σ½/D*=1 via prime hash. MAJOR. No free parameters.
[ ] n_ball_transformer     — V(2)/V(4) = π/2 EXACT. Peak n*=5.2570. V(16)≠d*. MAJOR.
[ ] singularity_null       — 42 classes / 84 on S¹⁵ / 168 composite. sedenion_bridge.py confirmed.
[ ] zd_monad               — Same as singularity_null. Separate paper angle: the monad's ZD geometry.

---

## Open Problems (no engine yet)

[ ] CMB local scale invariance (P6)
    Does D_f = φ−1 hold locally at every ℓ? Sliding-window D_f test.
    Engine to build: sliding_window_df.py using existing reconstruction arrays.

[ ] SPARC d* at R_virial
    Re-evaluate with R_virial from mass models instead of R_max.
    Engine: evaluator.py with sparc_σface.ptorrent (corrected j_expr).

[ ] SETI σ=½ discriminant
    Does σ=½ separate causally-ordered signals from noise in BL data?
    Engine: seti_breakthrough_σface.ptorrent (HDF5 mode).

[ ] Candida genome sedenion nature
    What ZD signature does the Candida genome have?
    candida-genome.txt moved to top-level — engine not built.

[ ] TCGA cancer ZD signatures (D-CHEM P1)
    Do cancer types separate in ZD space?
    Engine: tier9_chem + TCGA dataset.

---

## Open Derivations (formal proofs pending)

[ ] Skip-index theorem: V(-2k) = 0 traversal costs zero Noether charge.
    The negative-dimensional zero lattice = complete index of computable skips.

[ ] Yang-Mills mass gap: formal connection δ = Ω_ZS − d*·ln10 → Clay problem.

[ ] BAO freeze at n*: n* ≈ 5.257 = BAO freeze point by dimensional analysis.
    Formal derivation connecting n* to sedenion/octonion boundary energies.

[ ] D_f = φ−1 from Three Faces: axiomatic form of the opposition constraint derivation.

[ ] Adjoint drug criterion: B̂_drug = R̂_cancer† — formal construction from ZD signature.

# Update 2026-11-19
[ ] WitchesHat parent paper v0.2 — read sections 7–14 of `WitchesHat/README.md` with the author; write the introduction (problem and the way around it) only after that discussion.
[ ] The tip distance (0.2189 depth-units at E = 0): dependence on E, tilt g, hat shape, unit convention; which is physical.
[ ] Time–length swap: Eisenhart–Duval lift; static ↔ time-dependent swap-partner conjecture (the original L_dynamic as the swap image of the static hat); Smith z → 1/z against v → 1/v.
[ ] Horizon reading (the horizon as the time distortion; we are inside at the end of the hole's life): which metric; the Penrose boundary; link to Part G.
[ ] Papers updated 2026-11-19 with the measured L_NN/L_(I|O) corrections and the horizon/Smith–Penrose results: PhiSpiral (2), TheInterface, FastInverse, BoxkiteHyperGyroscope, Telperion, PiFromAbove; on their branches: DeSitterCavitation, EventHorizonCrossingSimulation, AddScaleSign.
[ ] ScalarContextPropagation: MOVED to VAPMIP/ScalarContextPropagation on 2026-11-20 (proprietary licensing); NOT updated; to be discussed with the author first (it mentions the Smith chart and L_(I|O)).
- [ ] EquationSpace — stub 2026-11-19: the author's definition (permutation space of all equations from 0_RB), records found, counts measured; claim and definition of a point to be discussed
- [ ] Papers updated 2026-11-19 (c) with units/flattening/ħ-emergence notes: NegatingUncertainty, FastInverse, TheInterface, PiFromAbove, Telperion, addenda IV and VIII (Λ_QCD/M_Planck is 1.6×10⁻²⁰, not 10⁻¹⁷), WitchesHat H_constants + parent §15, AddScaleSign, DStarRG (branches); ScalarContextPropagation deferred for discussion

- [ ] **HyperindexingSystem: the text-only Midline address** (four digits, 52 list indexes, digits and numbers by another method): see `HyperindexingSystem/TODO.md`. Author's next engineering goal, 2026-11-27; not to be built until he says go.
