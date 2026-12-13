import struct, numpy as np, pandas as pd
from scipy.stats import rankdata, shapiro
from itertools import product
from math import comb
# Reader for the specific archived SPSS SAV file (little-endian, byte-compressed).
# The dictionary ends at byte 2154 and the file contains 72 cases of 18 slots.
import sys
from pathlib import Path
source = Path(sys.argv[1]) if len(sys.argv)>1 else Path('Realresults_Corrected.sav')
p=source.read_bytes()
assert p[:4] == b'$FL2' and struct.unpack_from('<i',p,68)[0] == 18 and struct.unpack_from('<i',p,80)[0] == 72
off=2154; out=[]
while len(out)<72*18:
 codes=p[off:off+8];off+=8
 for c in codes:
  if c==0:continue
  if c==252:break
  if c==253:out.append(p[off:off+8]);off+=8
  elif c==254:out.append(b' '*8)
  elif c==255:out.append(float('nan'))
  else:out.append(float(c-100))
  if len(out)==72*18:break

def num(a):return struct.unpack('<d',a)[0] if isinstance(a,bytes) else a
def st(*a):return b''.join(a).decode().strip()
rows=[]
for i in range(72):
 a=out[i*18:(i+1)*18];rows.append([num(a[0]),st(a[1]),st(*a[2:4]),st(a[4]),st(*a[5:7]),*[num(x) for x in a[7:11]],st(a[11]),*[num(x) for x in a[12:]]])
df=pd.DataFrame(rows,columns=['Sprint','Model','Strategy','Run','Evaluability','ISC','CDS','EA','Overall','TimeString','Filter','ModelCode','StrategyCode','EvalCode','NRE','Time']); print(df.head().to_string());print(df.groupby(['Model','Strategy'])[['CDS','EA','Time']].agg(['count','mean','std']).to_string());print(df.groupby(['Model','Strategy','Sprint'])[['CDS','EA','Time']].mean().to_string())

def exact(x,y):
 n,m=len(x),len(y); ranks=np.rint(rankdata(np.r_[x,y])*2).astype(int); obs=int(sum(ranks[:n])); center=n*(n+m+1); counts=[{} for _ in range(n+1)];counts[0][0]=1
 for r in ranks:
  for k in range(n,0,-1):
   for s,v in counts[k-1].items():counts[k][s+r]=counts[k].get(s+r,0)+v
 return sum(v for s,v in counts[n].items() if abs(s-center)>=abs(obs-center))/comb(n+m,n)

def effect(x,y):return np.sign(x[:,None]-y[None,:]).mean()
for strat,metric in [('Generation','CDS'),('Generation','EA'),('Update','CDS'),('Update','EA'),('Generation','Time')]:
 a=df[(df.Strategy==strat)&(df.Model=='ChatGPT')].dropna(subset=[metric]);b=df[(df.Strategy==strat)&(df.Model=='Claude')].dropna(subset=[metric]);x=a[metric].to_numpy();y=b[metric].to_numpy(); print(strat,metric,'n',len(x),len(y),'p',exact(x,y),'r',effect(x,y)); print('SW',shapiro(x) if np.ptp(x) else 'constant',shapiro(y) if np.ptp(y) else 'constant')
 rng=np.random.default_rng(42); k='Sprint' if strat=='Generation' else 'Run'; ac=[g[metric].to_numpy() for _,g in a.groupby(k)];bc=[g[metric].to_numpy() for _,g in b.groupby(k)]; aa=rng.integers(len(ac),size=(20000,len(ac)));bb=aa if strat=='Generation' else rng.integers(len(bc),size=(20000,len(bc))); vals=[effect(np.concatenate([ac[i] for i in ii]),np.concatenate([bc[j] for j in jj])) for ii,jj in zip(aa,bb)]; print('CI',np.percentile(vals,[2.5,97.5]))
for metric in ['CDS','EA']:
 t=df[df.Strategy=='Generation'].groupby(['Sprint','Model'])[metric].mean().unstack(); diff=(t.ChatGPT-t.Claude).round(10);v=diff[diff!=0];r=rankdata(abs(v));wplus=r[v>0].sum();wmin=r[v<0].sum();p=np.mean([abs(np.dot(s,r))>=abs(wplus-wmin)-1e-9 for s in product([-1,1],repeat=len(r))]);print('wilcoxon',metric,diff.tolist(),min(wplus,wmin),p)
