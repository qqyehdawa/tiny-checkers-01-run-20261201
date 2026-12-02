import json,os,sys
from urllib.request import*
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
M=100000
S=[-1]*128
J=[-1]*128
for q in range(32):
 r,f=q//4,(q%4)*2+(q//4)%2
 for d in range(4):
  a=1 if d<2 else -1;b=-1 if d%2==0 else 1
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+y//2
C=(15<<28,15)
P=(-2,8,4,8,1,1,1,-1,1,6,6,3,6,9,9,4,8,13,13,10,15,18,18,13,20,22,22,22,0,0,0,-2)
Q=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
def L(m):return (m&-m).bit_length()-1
def E(B,W,K):
 a=b=0
 m=B
 while m:
  q=L(m);m&=m-1
  if K>>q&1:a+=275;b+=Q[q]
  else:a+=100;b+=P[q]
 m=W
 while m:
  q=L(m);m&=m-1
  s=31-q
  if K>>q&1:a-=275;b-=Q[s]
  else:a-=100;b-=P[s]
 c=(B|W).bit_count()
 return a+b+a*(24-c)//96
def j(q,k,f,l,o,t,n,p,w,v):
 y=0
 for d in range(f,l+1):
  e=J[q*4+d]
  if e<0 or o>>e&1:continue
  z=S[q*4+d]
  if not t>>z&1:continue
  y=1
  u=n|1<<z
  if not k and w>>e&1:v.append((p+(e,),u,1))
  else:j(e,k,f,l,o&~(1<<z),t&~(1<<z),u,p+(e,),w,v)
 if not y and n:v.append((p,n,0))
def G(B,W,K,s):
 u=B if s==0 else W
 t=W if s==0 else B
 o=B|W
 w=C[s]
 a=0 if s==0 else 2
 v=[];h=[]
 m=u
 while m:
  q=L(m);m&=m-1
  k=K>>q&1
  if k:j(q,k,0,3,o&~(1<<q),t,0,(q,),w,v)
  else:j(q,k,a,a+1,o&~(1<<q),t,0,(q,),w,v)
  f,l=(0,3) if k else (a,a+1)
  for d in range(f,l+1):
   y=S[q*4+d]
   if y>=0 and not o>>y&1:h.append(((q,y),0,1 if not k and w>>y&1 else 0))
 if v:
  d=[];e=set()
  for x in v:
   z=(x[0][0],x[0][-1],x[1])
   if z not in e:e.add(z);d.append(x)
  return d,1
 return h,0
def D(B,W,K,s,v):
 p,c,w=v
 f,t=p[0],p[-1]
 if s==0:B^=1<<f|1<<t;W&=~c
 else:W^=1<<f|1<<t;B&=~c
 K&=~c
 if w:K|=1<<t
 elif K>>f&1:K^=1<<f|1<<t
 return B,W,K
T={}
H={}
N=0
A=0
O=Exception
def R(B,W,K,s,d,a,b,p,q):
 global N
 N+=1
 if N>A:raise O()
 if q>=40:return 0
 y=B|(W<<32)|(K<<64)|(q<<96)|(s<<102)
 e=T.get(y)
 z=None
 if e is not None:
  v,g,h,z=e
  if g>=d:
   v-=p*((v>M-200)-(v<-M+200))
   if h==1:return v
   if h==2 and v>a:a=v
   elif h==3 and v<b:b=v
   if a>=b:return v
 v,c=G(B,W,K,s)
 if not v:return -M+p
 if d<=0 and not c:
  r=E(B,W,K)
  return r if s==0 else -r
 if z is not None:
  for i,x in enumerate(v):
   if x[0][0]==z[0] and x[0][-1]==z[1]:v[0],v[i]=v[i],v[0];break
 k=H.get(p)
 if k is not None:
  for i in range(1,len(v)):
   if (v[i][0][0],v[i][0][-1])==k:v[1],v[i]=v[i],v[1];break
 if c:v.sort(key=lambda x:-x[1].bit_count())
 u=-M-1
 n=None
 g=a
 for x in v:
  B2,W2,K2=D(B,W,K,s,x)
  r=-R(B2,W2,K2,1-s,d-1,-b,-g,p+1,0 if x[1] else q+1)
  if r>u:u=r;n=(x[0][0],x[0][-1])
  if r>g:
   g=r
   if g>=b:
    if not c:H[p]=n
    break
 if len(T)>300000:T.clear()
 if u<=a:h=3
 elif u>=b:h=2
 else:h=1
 T[y]=(u+p*((u>M-200)-(u<-M+200)),d,h,n)
 return u
def t(B,W,K,s,q,A2):
 global N,A
 v,_=G(B,W,K,s)
 if len(v)==1:return v[0]
 A=A2;N=0
 u=v[0]
 d=1
 while d<=64:
  try:
   for i,x in enumerate(v):
    if x[0][0]==u[0][0] and x[0][-1]==u[0][-1]:v[0],v[i]=v[i],v[0];break
   n=None;r=-M-1;g=-M
   for x in v:
    B2,W2,K2=D(B,W,K,s,x)
    w=-R(B2,W2,K2,1-s,d-1,-M,-g,1,0 if x[1] else q+1)
    if w>r:r=w;n=x
    if w>g:g=w
   u=n;d+=1
  except O:break
 return u
Y=[800]*3+[2500,6000]+[12000]*4+[15000]*4
def P2(h,b):
 q=Request(U+h,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(f"{h}: {e}")
while 1:
 g=P2("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split()
  B=W=K=0
  for i,c in enumerate(z[0]):
   if c!='.':
    d=1<<i
    if c in 'bB':B|=d
    else:W|=d
    if c.isupper():K|=d
  s=z[1]=='w'
  q=int(z[2])
  l=g.get("level",5)
  v=t(B,W,K,s,q,Y[l] if 0<=l<len(Y) else 20000)
  g=P2("/move",{"game":g["game"],"move":"".join(F[(x%4)*2+(x//4)%2]+str(x//4+1) for x in v[0])})
