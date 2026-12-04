from json import*
from os import environ as O
from random import Random
from urllib.request import*
U=O["MAKEFUN_ENV_URL"];I=range(32)
N=[[-1]*4 for _ in I]
for i in I:
 r,a=i>>2,i&3;f=a*2+(r&1);k=0
 for x in(-1,1):
  for y in(-1,1):
   s,t=r+x,f+y
   if 0<=s<8 and 0<=t<8:N[i][k]=(s<<2)+((t-(s&1))>>1)
   k+=1
M=((2,3),(0,1));K=(0,1,2,3);P=(7,0)
Q=[chr(97+((i&3)*2+((i>>2)&1)))+str((i>>2)+1) for i in I]
V=(0,100,175,-100,-175)
S=[[0]*32 for _ in I]
for i in I:
 r,a=i>>2,i&3;f=a*2+(r&1)
 m=6*r+(4 if 2<=f<6 else 0)+(5 if r<1 else 0)-(4 if f in(0,7) else 0)
 S[1][i]=S[3][i]=m;S[2][i]=S[4][i]=8*min(2,min(r,7-r))+5*min(2,min(f,7-f))
R=Random(20191201)
Z=[[R.getrandbits(64) for _ in I] for _ in I]
B=bytearray(32);G=[0]*2;T={};ST=[];Y=100000;ND=0;BD=9000
def ps(p):
 G[0]=G[1]=0
 for i in range(32):
  v=".bBwW".find(p[i]);B[i]=v;G[0]+=V[v]+S[v][i];G[1]^=Z[v][i]
def gn(s,co=0):
 o=[];lo,hi=(1,2) if s<1 else (3,4);el,eh=(3,4) if s<1 else (1,2);dm=M[s]
 for i in range(32):
  p=B[i]
  if p<lo or p>hi:continue
  kg=p&1==0
  for d in K if kg else dm:
   j=N[i][d]
   if j<0:continue
   q=B[j]
   if q<el or q>eh:continue
   l=N[j][d]
   if l<0 or B[l]:continue
   B[i]=B[j]=0;pr=(not kg) and l>>2==P[s];B[l]=(2 if s<1 else 4) if pr else p
   if pr:o.append((i,(i,l),(j,)))
   else:
    b=jp(l,p,s,(i,l),(j,))
    o.extend(b if b else [(i,(i,l),(j,))])
   B[l]=0;B[j]=q;B[i]=p
 if o or co:return o
 for i in range(32):
  p=B[i]
  if p<lo or p>hi:continue
  for d in K if p&1==0 else dm:
   l=N[i][d]
   if l>=0 and not B[l]:o.append((i,(i,l),()))
 return o
def jp(i,p,s,pa,ca):
 o=[];lo,hi=(3,4) if s<1 else (1,2);kg=p&1==0
 for d in K if kg else M[s]:
  j=N[i][d]
  if j<0:continue
  q=B[j]
  if q<lo or q>hi:continue
  l=N[j][d]
  if l<0 or B[l]:continue
  B[i]=B[j]=0;pr=(not kg) and l>>2==P[s];B[l]=(2 if s<1 else 4) if pr else p
  if pr:o.append((pa[0],pa+(l,),ca+(j,)))
  else:
   b=jp(l,p,s,pa+(l,),ca+(j,))
   o.extend(b if b else [(pa[0],pa+(l,),ca+(j,))])
  B[l]=0;B[j]=q;B[i]=p
 return o
def mk(mv,s):
 f,pa,ca=mv;p=B[f];G[0]-=V[p]+S[p][f];G[1]^=Z[p][f];B[f]=0;r=[]
 for j in ca:
  q=B[j];G[0]-=V[q]+S[q][j];G[1]^=Z[q][j];B[j]=0;r.append((j,q))
 l=pa[-1];n=(2 if s<1 else 4) if (p==1 or p==3) and l>>2==P[s] else p
 B[l]=n;G[0]+=V[n]+S[n][l];G[1]^=Z[n][l];ST.append((f,p,l,n,r))
def um():
 f,p,l,n,r=ST.pop();G[0]-=V[n]+S[n][l];G[1]^=Z[n][l];B[l]=0
 for j,q in r:B[j]=q;G[0]+=V[q]+S[q][j];G[1]^=Z[q][j]
 B[f]=p;G[0]+=V[p]+S[p][f];G[1]^=Z[p][f]
def hc(s):
 lo,hi=(1,2) if s<1 else (3,4);el,eh=(3,4) if s<1 else (1,2);dm=M[s]
 for i in I:
  p=B[i]
  if p<lo or p>hi:continue
  for d in K if p&1==0 else dm:
   j=N[i][d]
   if j>=0 and el<=B[j]<=eh:
    l=N[j][d]
    if l>=0 and not B[l]:return 1
 return 0
def ab(s,d,al,be,nc,pl):
 global ND
 ND+=1
 if ND>BD:raise Exception
 if nc>39:return 0
 if d<1:
  if not hc(s):
   v=G[0] if s<1 else -G[0]
   return v*(40-nc)//40 if nc>20 and v>0 else v
  mv=gn(s,1)
 else:
  mv=gn(s)
  if not mv:return -Y+pl
 k=G[1]^(1 if s else 0);e=T.get(k);pv=None
 if e:
  if e[0]>=d:
   if e[1]==0 or e[1]==1 and e[2]>=be or e[1]==2 and e[2]<=al:return e[2]
  pv=e[3]
 a0=al;bs=-Y;bm=None
 if len(mv)>1:
  mv.sort(key=lambda m:-len(m[2]))
  if pv in mv:mv.remove(pv);mv.insert(0,pv)
 fr=1
 for m in mv:
  mk(m,s);z=0 if m[2] else nc+1
  v=-ab(1-s,d-1,-be,-al,z,pl+1)
  if not fr and al<v<be:v=-ab(1-s,d-1,-be,-al,z,pl+1)
  um();fr=0
  if v>bs:bs,bm=v,m
  if v>al:al=v
  if al>=be:break
 T[k]=(d,0 if bs<=a0 else (1 if bs>=be else 2),bs,bm)
 return bs
def ch(s,lg):
 global ND
 b0=lg[0];ND=0
 if len(T)>4e5:T.clear()
 for d in range(1,40):
  al=-Y;bm=None;bs=-Y
  mv=sorted(lg,key=lambda m:-len(m[2]))
  if b0 in mv:mv.remove(b0);mv.insert(0,b0)
  try:
   fr=1
   for m in mv:
    mk(m,s);z=0 if m[2] else 1
    v=-ab(1-s,d-1,-Y,-al,z,1)
    if not fr and v>al:v=-ab(1-s,d-1,-Y,-al,z,1)
    um();fr=0
    if v>bs:bs,bm=v,m
    if v>al:al=v
  except Exception:break
  if bm:b0=bm
  if bs>Y//2 or (d>3 and ND>BD):break
 return b0
def po(p,b):
 with urlopen(Request(U+p,data=dumps(b).encode(),headers={"content-type":"application/json"})) as r:return load(r)
while 1:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"];ps(p);s=0 if p[33]=="b" else 1;mv=gn(s)
  m=ch(s,mv) if len(mv)>1 else mv[0]
  g=po("/move",{"game":g["game"],"move":"".join(Q[x] for x in m[1])})
