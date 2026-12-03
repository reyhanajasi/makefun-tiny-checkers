import os,json,urllib.request as U
F=[];R=[];NM=[];ST=[];JP=[]
for r in range(8):
 for k in range(4):
  f=2*k+(r&1);F.append(f);R.append(r);NM.append("abcdefgh"[f]+str(r+1))
def SQ(f,r):
 return r*4+f//2 if 0<=f<8 and 0<=r<8 and (f&1)==(r&1) else -1
D=[(1,1),(-1,1),(1,-1),(-1,-1)]
for i in range(32):
 st=[];jp=[]
 for df,dr in D:
  m=SQ(F[i]+df,R[i]+dr);l=SQ(F[i]+2*df,R[i]+2*dr)
  st.append(m);jp.append((m,l) if m>=0 and l>=0 else None)
 ST.append(st);JP.append(jp)
def own(p,s): return p!=0 and (p<3)==(s==0)
def foe(p,s): return p!=0 and (p<3)!=(s==0)
def dirs(p,s): return (0,1,2,3) if p in (2,4) else ((0,1) if s==0 else (2,3))
def caps(b,i,s):
 p=b[i];out=[]
 for d in dirs(p,s):
  j=JP[i][d]
  if j:
   m,l=j;q=b[m]
   if foe(q,s) and not b[l]:
    b[i]=0;b[m]=0;b[l]=p
    if (p==1 and R[l]==7) or (p==3 and R[l]==0): out.append((l,))
    else:
     sub=caps(b,l,s)
     if sub: out+=[(l,)+t for t in sub]
     else: out.append((l,))
    b[i]=p;b[m]=q;b[l]=0
 return out
def moves(b,s):
 cs=[]
 for i in range(32):
  if own(b[i],s): cs+=[(i,)+t for t in caps(b,i,s)]
 if cs: return cs
 ms=[]
 for i in range(32):
  p=b[i]
  if own(p,s):
   for d in dirs(p,s):
    j=ST[i][d]
    if j>=0 and not b[j]: ms.append((i,j))
 return ms
def apply(b,mv):
 b=b[:];p=b[mv[0]];b[mv[0]]=0
 for a,c in zip(mv,mv[1:]):
  if abs(R[c]-R[a])==2: b[SQ((F[a]+F[c])//2,(R[a]+R[c])//2)]=0
 if p==1 and R[mv[-1]]==7: p=2
 if p==3 and R[mv[-1]]==0: p=4
 b[mv[-1]]=p;return b
def ev(b,s):
 t=0
 for i in range(32):
  p=b[i]
  if p:
   r=R[i];c=3 if 1<F[i]<6 else 0
   if p==1: t+=100+7*r+c
   elif p==3: t-=100+7*(7-r)+c
   elif p==2: t+=285+2*c
   else: t-=285+2*c
 return t if s==0 else -t
def score(b,mv):
 t=0
 for a,c in zip(mv,mv[1:]):
  if abs(R[c]-R[a])==2:
   q=b[SQ((F[a]+F[c])//2,(R[a]+R[c])//2)];t+=285 if q in (2,4) else 100
 if b[mv[0]] in (1,3) and R[mv[-1]] in (0,7): t+=40
 return t
INF=10**9;CAP=8000;TT={};N=0;TN=0
class X(Exception): pass
def Q(b,s,a,be):
 global N;N+=1
 if N>CAP: raise X
 cs=[]
 for i in range(32):
  if own(b[i],s): cs+=[(i,)+t for t in caps(b,i,s)]
 if not cs: return ev(b,s)
 cs.sort(key=lambda mv:score(b,mv),reverse=True)
 best=-INF
 for mv in cs:
  v=-Q(apply(b,mv),1-s,-be,-a)
  if v>best: best=v
  if v>a: a=v
  if a>=be: break
 return best
def S(b,s,d,a,be,ply):
 global N;N+=1
 if N>CAP: raise X
 if d<=0: return Q(b,s,a,be)
 k=(bytes(b),s,d);e=TT.get(k);tm=None
 if e:
  v,f,tm=e
  if f==0: return v
  if f==1: a=max(a,v)
  else: be=min(be,v)
  if a>=be: return v
 ms=moves(b,s)
 if not ms: return -100000+ply
 ms.sort(key=lambda mv:(mv==tm,score(b,mv)),reverse=True)
 best=-INF;bm=ms[0];oa=a
 for mv in ms:
  v=-S(apply(b,mv),1-s,d-1,-be,-a,ply+1)
  if v>best: best=v;bm=mv
  if v>a: a=v
  if a>=be: break
 TT[k]=(best,0 if oa<best<be else (1 if best>oa else 2),bm)
 return best
def choose(b,s):
 ms=moves(b,s)
 if len(ms)==1: return ms[0]
 global N,TN,CAP
 CAP=8000 if TN<5000000 else 3000
 best=ms[0]
 for d in range(1,13):
  N=0;cur=best;v=-INF;a=-INF
  ms.sort(key=lambda mv:(mv==best,score(b,mv)),reverse=True)
  try:
   for mv in ms:
    w=-S(apply(b,mv),1-s,d-1,-INF,-a,1)
    if w>v: v=w;cur=mv
    if w>a: a=w
  except X: TN+=N;break
  TN+=N;best=cur
 return best
E=os.environ["MAKEFUN_ENV_URL"]
CH={".":0,"b":1,"B":2,"w":3,"W":4}
def post(p,o):
 q=U.Request(E+p,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 return json.loads(U.urlopen(q,timeout=60).read())
lg=0
while True:
 g=post("/game",{})
 if g.get("status")=="done": break
 if g.get("game")!=lg: TT.clear();lg=g.get("game")
 while g.get("status")=="your_move":
  w=g["position"].split();b=[CH[c] for c in w[0]];s=0 if w[1]=="b" else 1
  t="".join(NM[i] for i in choose(b,s))
  if t not in g["legal_moves"]: t=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":t})
