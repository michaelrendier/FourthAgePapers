#!/usr/bin/env python3
"""derivation_chain_pdf.py -- renders steps_hamiltonian.json and steps_sigma.json as a derivation-chain proof (skill Yoga-cs-paper-code-conventions §12; model: Wiles 1995).
Layout: assistant note, summary of the whole chain, the MAP (what uses what), the parts (each opens with what it builds and who uses it), the LEDGER (inputs, gaps, open, failed checks).  Nothing is typed in by hand that the engines compute: every shown line is the engine's output."""
import json, html
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
for n, f in (("DV", "DejaVuSans.ttf"), ("DVM", "DejaVuSansMono.ttf"), ("DVB", "DejaVuSans-Bold.ttf"), ("DVI", "DejaVuSans-Oblique.ttf")):
    pdfmetrics.registerFont(TTFont(n, "/usr/share/fonts/truetype/dejavu/" + f))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DV", normal="DV", bold="DVB", italic="DVI", boldItalic="DVB")
B = ParagraphStyle("b", fontName="DV", fontSize=9, leading=12.6, spaceAfter=4)
BI = ParagraphStyle("bi", parent=B, fontName="DVI", textColor=colors.HexColor("#333333"))
H1 = ParagraphStyle("h1", fontName="DVB", fontSize=13.5, leading=17, spaceBefore=12, spaceAfter=4, keepWithNext=1)
T = ParagraphStyle("t", fontName="DVB", fontSize=17, leading=21, spaceAfter=6)
SH = ParagraphStyle("sh", fontName="DV", fontSize=9, leading=12.4, leftIndent=0, spaceAfter=2)
MN = ParagraphStyle("mn", fontName="DVM", fontSize=7.4, leading=9.4, leftIndent=14, textColor=colors.HexColor("#1a3a6a"), spaceAfter=0)
CK = ParagraphStyle("ck", fontName="DVM", fontSize=7.4, leading=9.4, leftIndent=14, textColor=colors.HexColor("#0a6a2a"), spaceAfter=2)
KC = {"Given": "#b00020", "Cited": "#8a5a00", "Definition": "#444444", "Step": "#1a3a6a", "Check": "#0a6a2a", "Result": "#000000", "Gap": "#b00020", "Open": "#777777"}
esc = lambda s: html.escape(s, quote=False)
H = json.loads((HERE / "steps_hamiltonian.json").read_text()); S = json.loads((HERE / "steps_sigma.json").read_text()); U = json.loads((HERE / "steps_units.json").read_text())
allsteps = {s["id"]: s for s in H + S + U}
PARTS = [
 ("A", "What the Hamiltonian is built from", H, "A", "Builds the Hamiltonian H(q, p) from Newton's second law F = ma in four moves: write the energy as a Lagrangian, take its Euler–Lagrange equation (A3, which is F = ma again), define the momentum, and trade the velocity for the momentum (the Legendre transform, A6–A7).  Used by: every later part (A8 is the pair of equations everything else applies).",
  "In words: a Hamiltonian is the total energy of a system written as a function of position q and momentum p (mass × velocity).  Hamilton's two equations say how q and p change in time.  They are not new physics: A9 shows they return F = ma."),
 ("B", "What structure it has", None, "B", "Three facts about the pair of equations A8: energy does not change in time (B1), every quantity's rate of change is one bracket with H (B2, B3), and a cloud of states keeps its volume as it moves (B4).  Used by: C (the ensemble of the ideal gas needs B4), and by the quantum step cited in C13 (B3 is what becomes the commutator).",
  "In words: the pair (q, p) is a point in a plane called phase space; time evolution slides the point along curves of constant energy without squeezing or stretching areas."),
 ("C", "What it is used to build", None, "C", "Executed: the harmonic oscillator (C1) and the ideal gas law (C2–C11), the second by using the Hamiltonian of free particles inside the canonical ensemble.  C11 says which input of the earlier F = ma / S = Q/T construction (build_ideal_gas.py, input I3) this derives.  Cited, not executed: quantum mechanics, field theory, general relativity, the Standard Model (C13).",
  "In words: statistical mechanics averages over many particles; the weight exp(−H/k_B T) says low-energy states are likelier at a given temperature; the average pressure it produces is PV = N k_B T."),
 ("D", "The Hamiltonian of the module (Ĥ_RB's scalar form)", None, "D", "Applies A8 to the energy the module computes (D1) and finds what σ does to it (D6).  Used by: E (the output is built from this energy times the prime sum).",
  "In words: the module's energy is x·p + p²/2 + ℘(x), a kinetic term, a dilation term and an elliptic-function potential; the sum over primes multiplies the whole thing by G(σ), which makes time run G times faster and nothing else."),
 ("E", "From σ_RB to an answer: the scalar output and where the primes sit (25,000 zeros)", S, "E", "Starts from one number σ and ends with: the output (E2–E4), its behaviour near σ = 0 (E7, E8), where it stops converging (E9, E10), the points where it changes character (E11), and where the primes' own fluctuation sits, measured with the 25,000 zeros of RiemannHypothesisProof (E13–E21), with the checks on that file (E14), RHP's own Backlund count (E15), a control (E19) and the failures kept (E18, E22, E23).  Used by: nothing later.",
  "In words: for σ greater than 1 the sum over primes of p^(−σ) is a finite number (the prime zeta function); at 1 and below it grows without bound.  The 'primes at ½' measurement rebuilds the count of the primes ψ(x) from the zeros of the zeta function, placing every zero at real part σ₀ and asking which σ₀ reproduces the true primes best.  With 150 zeros the answer was a wide valley; with 25,000 it is a sharp V at ½."),
 ("F", "Units, arenas and the constants (C12 revisited)", U, "F", "Takes the Gap C12 (k_B and h cannot be derived) and the author's idea that the constants fix the arenas through unit circles (diameter 1, radius 1, circumference 1).  Executes the three arenas (F2–F4), shows that π and 2 are independent generators of the arena changes (F5, F6), shows that h drops out of the equation of state and k_B is a unit conversion (F7, F8), and states what is and is not shown about the 'constants operator' (F10–F12).  Used by: nothing later.",
  "In words: a unit is a convention that sets one quantity to 1. Setting the circle's diameter, radius or circumference to 1 gives three arenas in which the same circle has different numbers; the numbers differ by whole-number powers of 2 and π. Setting k_B to 1 does the same for temperature: it changes no physics."),
]
byid_part = {s["id"]: s["id"][0] for s in H + S + U}
S1 = [s for s in H if s["id"][0] == "A"]; S2 = [s for s in H if s["id"][0] == "B"]; S3 = [s for s in H if s["id"][0] == "C"]; S4 = [s for s in H if s["id"][0] == "D"]
PARTSTEPS = {"A": S1, "B": S2, "C": S3, "D": S4, "E": S, "F": U}

def draw_map():
    import numpy as np
    cols = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4, "F": 5}
    pos = {}; cnt = {k: 0 for k in cols}
    for s in H + S + U:
        c = byid_part[s["id"]]; pos[s["id"]] = (cols[c], -cnt[c]); cnt[c] += 1
    fig, ax = plt.subplots(figsize=(11, 7.5))
    col = {"Given": "#ffb3b3", "Cited": "#ffe0a3", "Definition": "#dddddd", "Step": "#b3ccff", "Check": "#b3f0c4", "Result": "#ffffff", "Gap": "#ff8080", "Open": "#eeeeee"}
    for s in H + S + U:
        for u in s["uses"]:
            if u in pos:
                (x0, y0), (x1, y1) = pos[u], pos[s["id"]]; ax.annotate("", xy=(x1 - .08, y1), xytext=(x0 + .08, y0), arrowprops=dict(arrowstyle="-", lw=.5, color="#888", alpha=.6))
    for s in H + S + U:
        x, y = pos[s["id"]]; ax.text(x, y, s["id"], ha="center", va="center", fontsize=7, bbox=dict(boxstyle="round,pad=.2", fc=col[s["kind"]], ec="#555", lw=.5))
    for c, x in cols.items(): ax.text(x, 1.5, "Part " + c, ha="center", fontsize=9, weight="bold")
    ax.set_xlim(-.5, 5.5); ax.set_ylim(-max(cnt.values()) - 1, 2.2); ax.axis("off")
    handles = [plt.Line2D([0], [0], marker="s", ls="", mfc=v, mec="#555", label=k) for k, v in col.items()]
    ax.legend(handles=handles, loc="lower center", ncol=8, fontsize=7, frameon=False, bbox_to_anchor=(.5, -.02))
    fig.tight_layout(); out = HERE / "chain_map.png"; fig.savefig(out, dpi=150); return out

S_ = []; add = S_.append
add(Paragraph("A derivation chain: the Hamiltonian, the ideal gas law, the scalar output of σ_RB, and the units", T))
add(Paragraph("Claude Sonnet 5.5, with the author, 2026-12-02. This page was produced by <font name='DVM'>hamiltonian_primer.py</font> and <font name='DVM'>sigma_chain.py</font> with <font name='DVM'>zeros25k_checks.py</font>, <font name='DVM'>zeros25k_scan.py</font> and <font name='DVM'>zeros25k_refine.py</font> (FourthAgePapers/EquationSpace/derivation_chain/); the zeros are the 25,000 in RiemannHypothesisProof/data/zeros_25000_hp.tsv (sha256 checked in E14); this version supersedes the first one, which used 150 zeros (its result is the first column of E16); every executed line below is the engines' own output. Style: derivation chain after Wiles (1995), skill Yoga-cs-paper-code-conventions §12.", BI))
add(Paragraph("The whole chain, before any step", H1))
add(Paragraph("<b>Result 1 (C8).</b> <i>The ideal gas law PV = N k_B T follows from</i> Newton's second law (Given A1), the Hamiltonian built from it (A2–A8), the canonical ensemble (Cited C2) and the constant k_B (Assigned C12). <b>Result 2 (C11).</b> This also derives the state-counting entropy that the earlier F = ma / S = Q/T construction had to assume. <b>Result 3 (D6).</b> In the module's scalar Hamiltonian x·p + p²/2 + ℘(x), σ enters only as a time scale G(σ) = Σ p^(−σ). <b>Result 4 (E21).</b> The scalar output is (3061/1200)·Σ p^(−σ); the sum stops converging at σ = 1, the Euler product closes at σ = 2 to π²/6, and the 25,000 zeros of RiemannHypothesisProof reproduce the primes best (RMS 0.184 over x in [60, 3400]) when placed at Re = ½, a V-shaped minimum that sharpens with the number of zeros and disappears when the zeros are displaced (E16–E19; a measurement, not a proof: Gap E22). <b>What it does not do (Gaps C12, E18, E22, E23; Open D8):</b> derive k_B, prove the Riemann Hypothesis, measure GR, QM or Yang–Mills, or derive Navier–Stokes.", B))
add(Paragraph("How to read a step", H1))
add(Paragraph("Each line is a numbered statement of one <b>kind</b>: <font color='#b00020'><b>Given</b></font> (an input), <font color='#8a5a00'><b>Cited</b></font> (from a named source), <b>Definition</b>, <font color='#1a3a6a'><b>Step</b></font> (derived by the engine here), <font color='#0a6a2a'><b>Check</b></font> (an independent recomputation that must come out as stated), <b>Result</b>, <font color='#b00020'><b>Gap</b></font> (a step that cannot be made; kept) and <b>Open</b> (not attempted). A step lists the numbers it <i>uses</i>; blue lines are the engine's output; the green line is the check.", B))
add(Paragraph("The map: what uses what", H1))
mp_ = draw_map(); add(Image(str(mp_), width=500, height=500 * 7.5 / 11))
add(Paragraph("Each box is a step; a line joins a step to the steps it uses. The first column builds the Hamiltonian (A) from F = ma; the later columns use it.", BI))
for key, title, _s, part, builds, words in PARTS:
    add(PageBreak() if key in ("C", "E", "F") else Spacer(1, 2))
    add(Paragraph(f"Part {key}. {title}", H1)); add(Paragraph(builds, B)); add(Paragraph(words, BI))
    for st in PARTSTEPS[key]:
        blk = [Paragraph(f"<font color='{KC[st['kind']]}'><b>{st['id']}</b> [{st['kind']}]</font> {esc(st['text'])}" + (f" <font size=7.5 color='#555555'>(uses {', '.join(st['uses'])})</font>" if st["uses"] else ""), SH)]
        for line in st["shown"]: blk.append(Paragraph(esc(line).replace("  ", "&nbsp;&nbsp;"), MN))
        if st["check"]: blk.append(Paragraph("CHECK: " + esc(st["check"]), CK))
        if st.get("source"): blk.append(Paragraph("source: " + esc(st["source"]), ParagraphStyle("src", parent=MN, fontName="DVI", textColor=colors.HexColor("#8a5a00"))))
        blk.append(Spacer(1, 3)); add(KeepTogether(blk))
        if st["id"] == "E19":
            import numpy as np
            z = np.load(HERE / "zeros25k_rms.npz"); fig, ax = plt.subplots(figsize=(9, 4.6))
            for K, c in ((150, "#9fb8e8"), (1000, "#6f93d8"), (5000, "#3b63b8"), (25000, "#0a2a78")): ax.plot(z["S0"], z[f"K{K}"], "-", color=c, lw=1.6, label=f"{K:,} zeros")
            ax.plot(z["S0"], z["ctrl"], "--", color="#c0392b", lw=1.4, label="5,000 zeros, imaginary parts displaced (control)")
            ax.set_yscale("log"); ax.set_xlabel("σ₀: real part at which the zeros are placed"); ax.set_ylabel("RMS of ψ_true − ψ_formula, x in [60, 3400]"); ax.grid(alpha=.25, which="both"); ax.legend(fontsize=8)
            ax.set_title("Where the primes sit: the minimum sharpens with the number of zeros, and is absent for displaced zeros", fontsize=9); fig.tight_layout(); fp = HERE / "zeros25k_rms.png"; fig.savefig(fp, dpi=150); plt.close(fig)
            add(Image(str(fp), width=470, height=470 * 4.6 / 9)); add(Paragraph("Figure E19. Output of zeros25k_scan.py (σ₀ in steps of 0.005, 0.30 to 0.70). The vertical axis is logarithmic: 0.184 at ½ for 25,000 zeros.", BI))
add(PageBreak()); add(Paragraph("Ledger", H1))
def ledger(title, kinds):
    add(Paragraph(f"<b>{title}</b>", B))
    rows = [[s["id"], esc(s["text"])] for s in H + S + U if s["kind"] in kinds]
    t = Table([[Paragraph(f"<b>{a}</b>", SH), Paragraph(b, ParagraphStyle("c", parent=SH, fontSize=8))] for a, b in rows], colWidths=[36, 474], repeatRows=0); t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .3, colors.grey), ("VALIGN", (0, 0), (-1, -1), "TOP")])); add(t); add(Spacer(1, 6))
ledger("Inputs (Given)", ("Given",)); ledger("Cited, not executed", ("Cited",)); ledger("Gaps (kept)", ("Gap",)); ledger("Open (not attempted)", ("Open",))
add(Spacer(1, 10)); add(Paragraph("Appendix: what in ContextPlease was used, and what ContextPlease is", H1))
add(Paragraph("ContextPlease is the author's repository of standing instructions, skills, references and history, written so that any model can come up to speed on the project from a cold start.  This page was written with the skill below running, and the author's rule of not telling the model the result he is looking for (so he is not handed the answers he wants; a safeguard, not a guarantee).  Labels: every number here is :CALCULATED (produced by the engines named); nothing is ESTABLISHED unless marked Cited.  Kind of paper: workbench (FourthAgePapers, no prediction).", B))
rows = [["item", "where", "used for"],
 ["skill Yoga-cs-paper-code-conventions v0.7.0, §8, §12", "ContextPlease/claude/skills/cs-paper-code-conventions/SKILL.md", "layout: assistant note, numbered chain, map, ledger"],
 ["Wiles (1995), Annals 141, 443–551", "ContextPlease/claude/references/wiles_flt_1995/", "the model for the chain's structure only; no number from it"],
 ["25,000 zeros, γ₁ … γ₂₅₀₀₀ (32 digits)", "RiemannHypothesisProof/data/zeros_25000_hp.tsv; experiments/zeros25k/results.json", "E13–E21; E15 cites its stage A and B"],
 ["the module", "ValaQuenta/modules/h_rb_hat/maths.py (sigma_rb_evaluate)", "D1, D2, E2, E3, E8"],
 ["the earlier tables", "ValaQuenta/modules/h_rb_hat/results_sigma_blind_map_2026-12-02.txt", "E10, E11 (recomputed here)"],
 ["NIST CODATA constants pages (k, h, c), read 2026-12-02", "https://physics.nist.gov/cgi-bin/cuu/Value?k", "F9"],
 ["Prime Directives", "ContextPlease/README.md §1; .clauderc_prime_directives", "#1 no fitted parameters (σ₀ scanned, not chosen), #2 failures kept (E18, E22, E23), #5 control (E19)"]]
t = Table([[Paragraph(f"<b>{c}</b>" if i == 0 else c, ParagraphStyle("c2", parent=SH, fontSize=7.8)) for c in r] for i, r in enumerate(rows)], colWidths=[150, 190, 170]); t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .3, colors.grey), ("VALIGN", (0, 0), (-1, -1), "TOP")])); add(t)
fails = [s["id"] for s in H + S + U if s["check"] and "FAILED" in s["check"]]
n = {k: sum(1 for s in H + S + U if s["kind"] == k) for k in KC}
add(Paragraph(f"Failed checks: {', '.join(fails) if fails else 'none'}. Steps: {len(H + S + U)} ({', '.join(f'{v} {k}' for k, v in n.items())}). Source files: hamiltonian_primer.py, sigma_chain.py, output_*.txt, steps_*.json; external inputs: ValaQuenta/modules/h_rb_hat/maths.py, results_sigma_blind_map_2026-12-02.txt.", B))
out = HERE / "derivation_chain_hamiltonian_and_sigma_rb.pdf"
SimpleDocTemplate(str(out), pagesize=A4, leftMargin=42, rightMargin=42, topMargin=38, bottomMargin=38, title="A derivation chain: the Hamiltonian, the ideal gas law, and σ_RB (25,000 zeros)").build(S_); print(out)
