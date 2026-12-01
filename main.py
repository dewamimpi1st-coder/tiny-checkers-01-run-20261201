import os,json,urllib.request as u
E=os.environ.get('MAKEFUN_ENV_URL','')
def P(p,d):
 q=u.Request(E+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
 return json.loads(u.urlopen(q).read())
def sq(n):return chr(97+n%8)+str(n//8+1)
A=0xfefefefefefefefe;H=0x7f7f7f7f7f7f7f7f
def S(b,d):return (b<<d if d>0 else b>>-d)&0xffffffffffffffff
def ap(st,i,p,l,m,c):
 a=list(st);a[i]^=p
 if c:a[i+1]|=l
 else:a[i]|=l
 j=0 if i>1 else 2;a[j]&=~m;a[j+1]&=~m
 return tuple(a)
def jm(st,s,i,p,q,c,kg):
 o=st[0]|st[1]|st[2]|st[3];e=st[2]|st[3] if s==0 else st[0]|st[1]
 ds=((9,H),(7,A),(-7,H),(-9,A)) if kg else ((9,H),(7,A)) if s==0 else ((-7,H),(-9,A))
 r=[]
 for d,m in ds:
  x=S(p&m,d)
  if x&e:
   y=S(x&m,d)
   if y and not y&o:
    n=y.bit_length()-1;cr=not kg and (n>55 if s==0 else n<8);t=ap(st,i,p,y,x,cr)
    if cr:r.append((q+(n,),t,c+1,1))
    else:
     z=jm(t,s,i,y,q+(n,),c+1,kg);r+=z if z else [(q+(n,),t,c+1,0)]
 return r
def gn(st,s):
 M=st[s*2];K=st[s*2+1];o=st[0]|st[1]|st[2]|st[3];r=[];x=M|K
 while x:
  p=x&-x;x^=p;g=bool(p&K);r+=jm(st,s,s*2+g,p,(p.bit_length()-1,),0,g)
 if r:return r
 x=M|K
 while x:
  p=x&-x;x^=p;g=bool(p&K);n=p.bit_length()-1
  for d,m in (((9,H),(7,A),(-7,H),(-9,A)) if g else ((9,H),(7,A)) if s==0 else ((-7,H),(-9,A))):
   y=S(p&m,d)
   if y and not y&o:
    k=y.bit_length()-1;cr=not g and (k>55 if s==0 else k<8);r.append(((n,k),ap(st,s*2+g,p,y,0,cr),0,1 if cr else 0))
 return r
def ev(st,s):
 v=m=c=0
 for i in range(4):
  b=st[i];g=100 if i%2==0 else 140
  if i>1:g=-g
  while b:
   q=b&-b;b^=q;n=q.bit_length()-1;r=n//8;f=n%8;c+=1
   if i%2==0:
    a=r if i==0 else 7-r;e=f if i==0 else 7-f;p=a*(a-1)//2+(a>1)+3*(2<=r<=5)*(2<=f<=5)-(f%7==0)+8*(a==0 and e in(2,6))+4*(a==0 and e==4)
   else:p=3*(min(f,7-f)+min(r,7-r))-6
   v+=g+(p if i<2 else -p);m+=g
 t=v+m*(24-c)//96
 return t+4 if s==0 else -t+4
TT={};KL={};HS={};N=[0];BD=15000
class X(Exception):pass
def qs(st,s,a,b,pl,nc,q):
 N[0]+=1
 if N[0]>BD:raise X
 if nc>=40:return 0
 mv=gn(st,s)
 if not mv:return -99999+pl
 if not mv[0][2] or q<=0:return ev(st,s)
 mv.sort(key=lambda m:-m[2])
 for m in mv:
  v=-qs(m[1],1-s,-b,-a,pl+1,0,q-1)
  if v>=b:return v
  if v>a:a=v
 return a
def sr(st,s,d,a,b,pl,nc):
 N[0]+=1
 if N[0]>BD:raise X
 if nc>=40:return 0
 if d<=0:return qs(st,s,a,b,pl,nc,10)
 k=(st,s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 mv=gn(st,s)
 if not mv:return -99999+pl
 t=e[3] if e else None;ao=a;bs=-999999;fl=2;bm=None
 mv.sort(key=lambda m:(m[0]==t,m[2],m[0] in KL.get(pl,()),m[3],HS.get(m[0][:2],0)),reverse=True)
 for m in mv:
  v=-sr(m[1],1-s,d-1,-b,-a,pl+1,0 if m[2] else nc+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=b:
   fl=1
   if not m[2]:KL[pl]=KL.get(pl,())[:1]+(m[0],);HS[m[0][:2]]=HS.get(m[0][:2],0)+d*d
   break
 if bs<=ao:fl=2
 elif bs<b:fl=0
 TT[k]=(d,bs,fl,bm[0])
 return bs
def be(st,s,nc):
 mv=gn(st,s)
 if len(mv)==1:return mv[0]
 if len(TT)>250000:TT.clear()
 N[0]=0;bs=mv[0];d=1
 try:
  while d<13:
   cb=None;bv=-999999
   for m in mv:
    v=-sr(m[1],1-s,d-1,-999999,999999,1,0 if m[2] else nc+1)
    if v>bv:bv=v;cb=m
   bs=cb;d+=1
 except X:pass
 return bs
def ps(z):
 a=z.split();t=a[0];bm=bk=wm=wk=0
 for i,c in enumerate(t):
  if c!='.':
   q=1<<((i//4)*8+(i%4)*2+((i//4)&1))
   if c=='b':bm|=q
   elif c=='B':bk|=q
   elif c=='w':wm|=q
   else:wk|=q
 return (bm,bk,wm,wk),0 if a[1]=='b' else 1,int(a[2])
def main():
 fb=0
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   try:
    if fb:mv=g['legal_moves'][0]
    else:
     st,s,nc=ps(g['position']);mv=''.join(sq(n) for n in be(st,s,nc)[0])
   except Exception:mv=g['legal_moves'][0]
   h=P('/move',{'game':g['game'],'move':mv})
   if h.get('status') in ('your_move','over'):g=h;fb=0
   elif h.get('status')=='done':return
   else:fb=1
if __name__=='__main__':main()
