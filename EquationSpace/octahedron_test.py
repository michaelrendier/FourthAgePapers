import json, itertools, random
import numpy as np
from collections import defaultdict
random.seed(20261202)
G=json.load(open('FourthAgePapers/EquationSpace/ledger/equation_graph.json'))
addr={n['id']:(n['address'] if n['address'] is not None else 9) for n in G['nodes']}   # 9 = untested
def matchings(vs):
    vs=list(vs)
    if not vs: yield []; return
    a=vs[0]
    for i in range(1,len(vs)):
        b=vs[i]; rest=vs[1:i]+vs[i+1:]
        for m in matchings(rest): yield [(a,b)]+m
def contrast(edges, amap, cl):
    size=defaultdict(int)
    for v,a in amap.items(): size[a]+=1
    w=defaultdict(int)
    for a,b in edges:
        x,y=amap[a],amap[b]
        if x!=y and x in cl and y in cl: w[tuple(sorted((x,y)))]+=1
    d={p:w.get(p,0)/(size[p[0]]*size[p[1]]) for p in itertools.combinations(sorted(cl),2)}
    best=None
    for m in matchings(sorted(cl)):
        ms=[tuple(sorted(p)) for p in m]; inn=np.mean([d[p] for p in ms]); out=np.mean([d[p] for p in d if p not in ms])
        r=inn/out if out>0 else 9
        if best is None or r<best[0]: best=(r,ms)
    return best, d
def run(name, edges, cl):
    obs,d=contrast(edges,addr,cl); null=[]
    ids=list(addr); vals=[addr[v] for v in ids]
    for _ in range(1000):
        p=vals[:]; random.shuffle(p); null.append(contrast(edges,dict(zip(ids,p)),cl)[0][0])
    null=np.array(null)
    print(f"{name}: clusters {sorted(cl)}; weakest perfect matching {obs[1]}  ratio (matched/other density) = {obs[0]:.3f}; null mean {null.mean():.3f} sd {null.std():.3f}; p(null <= obs) = {(null<=obs[0]).mean():.3f}")
    print("   densities (x1000):", {f"{a}-{b}":round(1000*v,2) for (a,b),v in sorted(d.items())})
E=G['definition_edges']; E3=G['shared_symbol_edges_k3']
run("definition network", E, {0,2,3,6,7,9})
run("definition network", E, {0,1,2,3,6,7})
run("shared symbols k>=3", E3, {0,2,3,6,7,9})
