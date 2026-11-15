"""Exhaustive sparse-slot ordering certificate for lower-grade V8 Wick squares."""
import itertools
import json
from pathlib import Path

base = [(0,1),(1,2),(3,4),(4,5)]
cross = [(a,b) for a in range(3) for b in range(3,6)]
records=[]
summary={}
for extra in (0,2,4,6,8):
    bucket=[]
    for edges in itertools.combinations_with_replacement(cross, extra):
        all_edges=base+list(edges)
        degree=[0]*6
        for a,b in all_edges:
            degree[a]+=1;degree[b]+=1
        if max(degree)>4:
            continue
        best=(-1,None,None,None)
        for v in range(6):
            rest=[a for a in range(6) if a!=v]
            for order in itertools.permutations(rest):
                done=set(); score=0
                for a in order:
                    incoming=sum((b in done) if a==c else (c in done) if a==b else 0 for b,c in all_edges)
                    score += min(incoming,degree[a]-incoming)
                    done.add(a)
                value=degree[v]+score
                if value>best[0]:
                    best=(value,v,order,score)
        rec={'extra':extra,'cross':edges,'degree':degree,'value':best[0],'vertex':best[1],'order':best[2],'score':best[3]}
        records.append(rec);bucket.append(rec)
    summary[extra]={'count':len(bucket),'minimum':min(r['value'] for r in bucket),'degree16_target':16-2*extra}
result={'description':'Two internal paths and an even number of cross-contraction edges; degree cap 4. Score is removed degree plus sum min(incoming, original degree minus incoming).','summary':summary,'witness':records}
Path(__file__).with_name('odd-tree-square-graph.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
print(json.dumps(summary,indent=2))
