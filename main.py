import json,os,sys,urllib.error,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
N=[F[(i%4)*2+i//4%2]+str(i//4+1)for i in range(32)]
S=[];J=[]
for i in range(32):
 r,h=divmod(i,4);f=h*2+r%2
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;c,d=a+dr,b+df
  S.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else-1)
  J.append(c*4+d//2 if 0<=c<8 and 0<=d<8 else-1)
A=[0,0,2,4,7,11,16,0]
P=[];K=[]
for i in range(32):
 r,h=divmod(i,4);f=h*2+r%2;v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
 P.append(v);K.append(3*(min(f,7-f)+min(r,7-r))-6)
B=6000;M=1e5;L=Q=0;X=False;H={}
def jump(i,p,path,taken,b,o):
 a,z=(0,4)if p&2 else((0,2)if p<3 else(2,4));more=False
 for d in range(a,z):
  j=J[i*4+d]
  if j<0 or b[j]:continue
  m=S[i*4+d];q=b[m]
  if not q or q>>2==p>>2:continue
  more=True;b[m]=0
  if not p&2 and(j>=28 if p<3 else j<4):o.append((path+(j,),taken+(m,)))
  else:jump(j,p,path+(j,),taken+(m,),b,o)
  b[m]=q
 if not more and taken:o.append((path,taken))
def gen(b,s):
 o=[]
 for i in range(32):
  p=b[i]
  if not p or p>>2!=s:continue
  b[i]=0;jump(i,p,(i,),(),b,o);b[i]=p
 if o:return o
 for i in range(32):
  p=b[i]
  if not p or p>>2!=s:continue
  a,z=(0,4)if p&2 else((0,2)if p<3 else(2,4))
  for d in range(a,z):
   j=S[i*4+d]
   if j>=0 and not b[j]:o.append(((i,j),()))
 return o
def apply(b,m,s):
 path,t=m;a,z=path[0],path[-1];p=b[a];tk=[b[x]for x in t]
 for x in t:b[x]=0
 b[a]=0;b[z]=p+1 if not p&2 and(z>=28 if s==0 else z<4)else p
 return tk,p
def undo(b,m,tk,p):
 path,t=m;b[path[-1]]=0;b[path[0]]=p
 for x,q in zip(t,tk):b[x]=q
def ev(b,s):
 mat=pos=mob=n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;k=p&2;v=K[i]if k else P[i]
  a,z=(0,4)if k else((0,2)if p<3 else(2,4))
  for d in range(a,z):
   j=S[i*4+d]
   if j>=0 and not b[j]:mob+=2 if p<3 else-2
  if p<3:mat+=130 if k else 100;pos+=v
  else:mat-=130 if k else 100;pos-=v
 mat+=mat*(24-n)//96
 return mat+pos+mob if s==0 else-mat-pos-mob
def search(b,s,quiet,ply,d,alpha,beta,first):
 global Q,X
 Q+=1
 if Q>=L:X=True;return 0
 if quiet>=40:return 0
 ms=gen(b,s)
 if not ms:return-M+ply
 if first+ply>=400:return 0
 if d<=0 and not ms[0][1]:return ev(b,s)
 def key(m):
  path,t=m
  if t:return-1000-sum(3 if b[x]&2 else 2 for x in t)*4-len(t)
  return-H.get((s,path[0],path[-1]),0)
 ms.sort(key=key);best=-M-1
 for m in ms:
  tk,p=apply(b,m,s)
  sc=-search(b,s^1,0 if tk else quiet+1,ply+1,d-1,-beta,-alpha,first)
  undo(b,m,tk,p)
  if X:return 0
  if sc>best:best=sc
  if sc>alpha:alpha=sc
  if alpha>=beta:
   if not m[1]:
    k=(s,m[0][0],m[0][-1]);H[k]=H.get(k,0)+d*d+1
   break
 return best
def choose(b,s,quiet,plies):
 global Q,L,X
 ms=gen(b,s)
 if len(ms)==1:return N[ms[0][0][0]]+"".join(N[x]for x in ms[0][0][1:])
 best=ms[0]
 for d in range(1,33):
  L=Q+B;X=False;alpha=-M-1;scored=[]
  for m in ms:
   tk,p=apply(b,m,s)
   sc=-search(b,s^1,0 if tk else quiet+1,1,d-1,-M-1,-alpha,plies)
   undo(b,m,tk,p)
   if X:break
   scored.append((sc,m))
   if sc>alpha:alpha=sc
  if X:break
  scored.sort(key=lambda x:-x[0]);best=scored[0][1];ms=[m for _,m in scored]
  if scored[0][0]>=M-100:break
 return N[best[0][0]]+"".join(N[x]for x in best[0][1:])
def post(path,body):
 req=urllib.request.Request(U+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(req)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{path}: HTTP {e.code} {e.read().decode(errors='replace')}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  q=g["position"].split();b=[".bB..wW".index(c)for c in q[0]]
  m=choose(b,0 if q[1]=="b" else 1,int(q[2]),g["plies"])
  g=post("/move",{"game":g["game"],"move":m})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
