#!/usr/bin/env python3
"""render_graph.py -- the Archimedes equation network (ledger/equation_graph.json) as a 4000 x 4000 SVG.
Layout: the eight octonion-half addresses e_0 ... e_7 (k = ADD 1 + SCALE 2 + SIGN 4, from reach_ledger.py) are eight clusters on a ring; rows that could not be tested numerically (operator forms, identities) form a ninth cluster;
the seven derivation witnesses sit at the centre.  Edges: blue = definition dependency (A uses a symbol B defines, drawn A -> B, opacity thin), green = rows sharing >= 3 symbols, gold = derivation witnesses.
Node colour: gold = L2 (an executed derivation reaches the row), white = L3 placed.   Run: ValaQuenta/.venv/bin/python render_graph.py"""
import json, math
from collections import defaultdict
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = json.loads((HERE / "ledger" / "equation_graph.json").read_text())
N = 4000; C = N / 2; BG = "#00093a"
cl = defaultdict(list)
for n in G["nodes"]: cl[n["address"] if n["address"] is not None else "n"].append(n["id"])
centre = {k: (C + 1250 * math.cos(2 * math.pi * k / 8 - math.pi / 2), C + 1250 * math.sin(2 * math.pi * k / 8 - math.pi / 2)) for k in range(8)}; centre["n"] = (C, C - 0)
pos = {}
for k, ids in cl.items():
    cx, cy = centre[k]; scale = 38 if k != "n" else 26
    if k == "n": cx, cy = C, C + 1700 - 1700 + 0
    for i, v in enumerate(ids):
        r = scale * math.sqrt(i + 0.5); a = i * 2.399963
        pos[v] = (cx + r * math.cos(a), cy + r * math.sin(a))
# the 'untested' cluster is placed at the lower middle so it does not sit on the witnesses
if "n" in cl:
    cx, cy = C, C + 1650
    for i, v in enumerate(cl["n"]):
        r = 24 * math.sqrt(i + 0.5); a = i * 2.399963; pos[v] = (cx + r * math.cos(a), cy + r * math.sin(a))
wit = sorted({e[0] for e in G["witness_edges"]})
for i, w in enumerate(wit): pos[w] = (C + 520 * math.cos(2 * math.pi * i / len(wit) - math.pi / 2), C + 520 * math.sin(2 * math.pi * i / len(wit) - math.pi / 2))
level = {n["id"]: n["level"] for n in G["nodes"]}; name = {n["id"]: n["name"] for n in G["nodes"]}
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{N}" height="{N}" viewBox="0 0 {N} {N}">', '<title>The Archimedes equation network: definition dependencies, shared symbols and derivation witnesses, on the octonion-half addresses</title>',
     f'<rect width="{N}" height="{N}" fill="{BG}"/>', f'<rect x="12" y="12" width="{N-24}" height="{N-24}" fill="none" stroke="#ff3b3b" stroke-width="10"/>']
for a, b in G["definition_edges"]:
    if a in pos and b in pos: o.append(f'<line x1="{pos[a][0]:.1f}" y1="{pos[a][1]:.1f}" x2="{pos[b][0]:.1f}" y2="{pos[b][1]:.1f}" stroke="#4aa3ff" stroke-opacity="0.13" stroke-width="1.2"/>')
for a, b in G["shared_symbol_edges_k3"]:
    if a in pos and b in pos: o.append(f'<line x1="{pos[a][0]:.1f}" y1="{pos[a][1]:.1f}" x2="{pos[b][0]:.1f}" y2="{pos[b][1]:.1f}" stroke="#3ddc84" stroke-opacity="0.45" stroke-width="1.6"/>')
for a, b in G["witness_edges"]:
    o.append(f'<line x1="{pos[a][0]:.1f}" y1="{pos[a][1]:.1f}" x2="{pos[b][0]:.1f}" y2="{pos[b][1]:.1f}" stroke="#ffd24a" stroke-opacity="0.85" stroke-width="2.4"/>')
for v, (x, y) in pos.items():
    if isinstance(v, str):
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="#ffd24a" stroke="#fff" stroke-width="3"/>'); continue
    r = 9 if level[v] == "L2" else 6; col = "#ffd24a" if level[v] == "L2" else "#e8ecff"
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" fill-opacity="{1.0 if level[v]=="L2" else 0.75}"><title>{name[v]}</title></circle>')
nm = {0: "e0  (no covariance mark)", 1: "e1  ADD", 2: "e2  SCALE", 3: "e3  ADD+SCALE", 4: "e4  SIGN", 5: "e5  ADD+SIGN", 6: "e6  SCALE+SIGN", 7: "e7  ADD+SCALE+SIGN"}
for k in range(8):
    x, y = centre[k]; o.append(f'<text x="{x:.0f}" y="{y-180:.0f}" fill="#ffffff" font-size="60" font-family="sans-serif" text-anchor="middle">{nm[k]}  ({len(cl.get(k, []))})</text>')
o.append(f'<text x="{C}" y="{C+1480}" fill="#ffffff" font-size="56" font-family="sans-serif" text-anchor="middle">operator forms and identities, not tested numerically ({len(cl.get("n", []))})</text>')
for i, w in enumerate(wit): 
    x, y = pos[w]; o.append(f'<text x="{x:.0f}" y="{y-26:.0f}" fill="#ffd24a" font-size="34" font-family="sans-serif" text-anchor="middle">{w[2:40]}</text>')
txt = ["The Archimedes equation network (503 rows of CANONICAL_MATHS.md)", "nodes: gold = reached by an executed derivation (28), white = placed (not derived)",
       "blue edges: definition dependency (A uses a symbol B defines), green: rows sharing ≥ 3 symbols, gold: derivation witnesses",
       "clusters: the octonion-half address e_k, k = ADD 1 + SCALE 2 + SIGN 4 (the generators the row is covariant under)", "the fractals (6,268) and the 65 Python formulas are placed, not drawn: see ledger/ and results 19"]
for i, t in enumerate(txt): o.append(f'<text x="90" y="{140+i*62}" fill="{"#ffffff" if i==0 else "#cfd8ff"}" font-size="{72 if i==0 else 44}" font-family="sans-serif">{t}</text>')
o.append("</svg>")
(HERE / "ledger" / "equation_graph.svg").write_text("\n".join(o), encoding="utf-8"); print("written", len(o), "elements")
