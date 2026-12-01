import json,os,urllib.request as R
M=(1<<64)-1
A=M//255
H=A<<7
K=M^M>>8
J=255
B=[(M>>8*i)<<(8*i+32)for i in range(4)]
W=[M>>(8*i+32)for i in range(4)]
X=0x3C3C3C3C0000
Y=((7,A),(9,H),(-7,H),(-9,A))
N=[0]
AA=[0]
BB=[12000]
T={}
L=[set() for _ in range(64)]
Z=[None,()]
U=os.environ['MAKEFUN_ENV_URL']
n=lambda b:b.bit_count()
S=lambda b,d:b<<d if d>0 else b>>-d
def E(bm,bk,wm,wk,s):
 a=n(bm)*100+n(bk)*170
 b=n(wm)*100+n(wk)*170
 c=d=0
 for i,x in enumerate(B):
  c+=n(bm&x)*(3*i+3)
  d+=n(wm&W[i])*(3*i+3)
 c+=n(bm&X)*3+n(bk&X)*4
 d+=n(wm&X)*3+n(wk&X)*4
 e=a+c-b-d
 if e:e+=e*(24-n(bm|bk|wm|wk))//64
 return e if s==0 else -e
def F(q,s,um,uk,tm,tk,p,c,k,u,o):
 t=tm|tk
 e=~(um|uk|t)&M
 v=0
 for d,f in Y:
  if not k and(u and d<0 or not u and d>0):continue
  if s&f:continue
  m=S(s,d)
  if not m&t or m&f:continue
  l=S(m,d)
  if not l&e:continue
  v=1
  z=l.bit_length()-1
  a=tm&~m
  b=tk&~m
  g=c|m
  if k:F(z,l,um,(uk^s)|l,a,b,p+(z,),g,k,u,o)
  else:
   if l&(K if u else J):o.append((p+(z,),g,1,0))
   else:F(z,l,um^s,uk,a,b,p+(z,),g,k,u,o)
 if not v and len(p)>1:o.append((p,c,0,k))
def G(um,uk,tm,tk,u,o):
 t=tm|tk
 e=~(um|uk|t)&M
 for p,k in((um,0),(uk,1)):
  s=0
  for d,f in(Y if k else((7,A),(9,H))if u else((-9,A),(-7,H))):
   w=S(p&~f,d)&t&~f
   w=S(w,d)&e
   s|=S(w,-2*d)&p
  while s:
   l=s&-s
   s^=l
   F(l.bit_length()-1,l,um,uk,tm,tk,(l.bit_length()-1,),0,k,u,o)
def Q(bm,bk,wm,wk,s,o):
 um,uk,u=(bm,bk,1)if s==0 else(wm,wk,0)
 e=~(bm|bk|wm|wk)&M
 for p,k in((uk,1),(um,0)):
  for a,f in(Y if k else(Y[:2]if u else Y[2:])):
   v=S(p&~f,a)&e
   while v:
    l=v&-v
    v^=l
    q=l.bit_length()-1
    o.append(((q-a,q),0,0 if k else l&(K if u else J)!=0,k))
def P(bm,bk,wm,wk,s,v):
 p,c,w,k=v
 a=1<<p[0]
 b=1<<p[-1]
 if s==0:
  if k:return bm,bk^a^b,wm&~c,wk&~c
  if w:return bm^a,bk|b,wm&~c,wk&~c
  return bm^a^b,bk,wm&~c,wk&~c
 if k:return bm&~c,bk&~c,wm,wk^a^b
 if w:return bm&~c,bk&~c,wm^a,wk|b
 return bm&~c,bk&~c,wm^a^b,wk
def O(v):
 return-(n(v[1])*1000+v[2]*500+(v[0]==Z[0])*100000+(v[0] in Z[1])*100)
def D(bm,bk,wm,wk,s,d,a,b,y):
 N[0]+=1
 if N[0]>BB[0]:raise TimeoutError
 z=(bm,bk,wm,wk,s)
 e=T.get(z)
 t=e[3]if e else None
 if e and e[0]>=d and(e[1]==0 or e[1]==1 and e[2]>=b or e[1]==2 and e[2]<=a):return e[2]
 um,uk,tm,tk,u=(bm,bk,wm,wk,1)if s==0 else(wm,wk,bm,bk,0)
 o=[]
 G(um,uk,tm,tk,u,o)
 if not o:
  if d<=0:return E(bm,bk,wm,wk,s)
  Q(bm,bk,wm,wk,s,o)
  if not o:return -100000+y
 Z[0]=t
 Z[1]=L[y]
 o.sort(key=O)
 x=-100000
 q=None
 h=2
 c=a
 for i,v in enumerate(o):
  r=P(bm,bk,wm,wk,s,v)
  if i==0:w=-D(*r,1-s,d-1,-b,-c,y+1)
  else:
   w=-D(*r,1-s,d-1,-c-1,-c,y+1)
   if c<w<b:w=-D(*r,1-s,d-1,-b,-c,y+1)
  if w>x:
   x=w
   q=v[0]
   if w>c:
    c=w
    h=0
    if c>=b:
     h=1
     if not v[1]:L[y].add(v[0])
     break
 if len(T)>3e5:T.clear()
 T[z]=(d,h,x,q)
 return x
def V(p):
 return ''.join(chr(97+(q&7))+str(q//8+1)for q in p)
def C(bm,bk,wm,wk,s):
 um,uk,tm,tk,u=(bm,bk,wm,wk,1)if s==0 else(wm,wk,bm,bk,0)
 o=[]
 G(um,uk,tm,tk,u,o)
 if not o:Q(bm,bk,wm,wk,s,o)
 if len(o)==1:return V(o[0][0])
 z=o[0]
 for d in range(2,31):
  BB[0]=9000 if AA[0]<3e6 else 7000 if AA[0]<6e6 else 5000
  N[0]=0
  try:
   Z[0]=z[0]
   Z[1]=()
   o.sort(key=O)
   b=-100000
   for i,v in enumerate(o):
    r=P(bm,bk,wm,wk,s,v)
    if i==0:w=-D(*r,1-s,d-1,-100000,100000,1)
    else:
     w=-D(*r,1-s,d-1,-b-1,-b,1)
     if w>b:w=-D(*r,1-s,d-1,-100000,-b,1)
    if w>b:
     b=w
     z=v
  except TimeoutError:break
 AA[0]+=N[0]
 return V(z[0])
def I(p,b):
 return json.load(R.urlopen(R.Request(U+p,data=json.dumps(b).encode())))
SQ=[1<<q for q in range(64)if(q//8+q)%2==0]
while 1:
 g=I('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  p=g['position'].split()
  bm=bk=wm=wk=0
  for i,ch in enumerate(p[0]):
   if ch!='.':
    q=SQ[i]
    if ch=='b':bm|=q
    elif ch=='B':bk|=q
    elif ch=='w':wm|=q
    else:wk|=q
  s=0 if p[1]=='b'else 1
  m=C(bm,bk,wm,wk,s)
  if m not in g['legal_moves']:m=g['legal_moves'][0]
  g=I('/move',{'game':g['game'],'move':m})

