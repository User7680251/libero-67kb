from dataclasses import dataclass as bQ;from types import SimpleNamespace as b;from math import sin,cos,exp,radians,hypot;import lzma,math as H,cv2 as K,numpy as J,re;import pkgutil,json;_t=lambda x:tuple(map(_t,x))if type(x)==list else x;G=_t(json.loads(pkgutil.get_data(__name__,'priors.json')));M=None;N=True;L=J.float32;A='approach';ac=False;ad=127.5;ae=range;C='descend';F='basket';O=K.GaussianBlur;P=K.INTER_LINEAR;af=max;Q=float;ag=round;I=J.arange;ah=min;t='inspect';a='transfer';ai=abs;U=J.array;V=H.cos;W=H.sin;Z=J.maximum;v=tuple;aj='lower';D='plate';X='uint8';r='withdraw';y='look';al=J.clip;s='drawer';am=100;i=G[0];an=J.exp;E=enumerate;R=J.uint8;ap=K.remap;aq=K.COLOR_RGB2GRAY;ar=K.RETR_EXTERNAL;at=K.findContours;au=K.morphologyEx;av=166.81;ax=.01;f='align';ay=J.minimum;k=J.frombuffer;aA=.002;aB=bool;x='survey';aC=J.sum;aD='lift';w='oven';aE=K.CHAIN_APPROX_SIMPLE;aH=len;aI=.004;aJ='abort';aK='close';aL='stove';aM=K.cvtColor;aN='f';aO=255;aP=int;aQ='top';aR='release';aS=J.asarray;aT=J.average;aU=J.deg2rad;aX=K.BORDER_CONSTANT;aY=K.warpPerspective;a_=J.ones;ba=sorted;bb=.04;bc=.25;bd=1.5;be=309;d=callable;bf=K.matchTemplate;bk=.013;bl=.022;bm=.061;bn='mug';bo='rim';bp=J.max;bq='clear';br='raise';bs=J.hypot;bt=J.int32;bu=K.split;bv=H.pi;bw=K.INTER_CUBIC;bx=K.MORPH_CLOSE;by=K.contourArea;bB=K.minMaxLoc;bE=.014;bF=.026;bG=.035;bH='cup';bI='pot';bJ=.0025;bK=.4368;bL=J.abs;bM=J.ptp;bN=K.LUT;bO='retract';bP=J.rad2deg;bR='[a-z]+';bS=K.resize
def m(b):a=radians(b)/2;return cos(a),sin(a),0,0
aw=m(0);u=0,0
def q(a,b):return hypot(a[0]-b[0],a[1]-b[1])
@bQ
class o:d:v;j:v;c:Q;o:Q;q:v=aw;w:v=M;k:Q=bJ;b:aP=10;l:aP=8;r:aB=ac;f:aB=ac;t:aP=0;e:v=M;g:v=M;s:v=M;m:v=u;p:v=u;n:Q=0;a:aB=ac
class bA:
 def __init__(S,x):S.x=S.L=x;S.b=y;S.o=S.m=S.ab=0;S.F=1.;S.B=M;S.A=G[35];S.aa=S.al()
 def action(S,im,x,wrist,pose):
  S.x=x
  if not S.o:S.aj(im,wrist,pose)
  elif im is not M:S.Z(im,wrist,pose)
  S.m+=1
  try:a=next(S.aa)
  except StopIteration:
   if S.b!=aJ:S.b='done'
   return M
  S.L=x;S.o+=1;return a
 @property
 def k(S):return S.x[7]-S.x[8]
 @property
 def n(S):return S.x[:3]*am
 def i(S,w,n,o,z,q=aw,V=ac,U=1,Y=ac,R=M,T=0,X=1,Z=M,W=M,O=ac,Q=ac):
  S.b=w;S.B=n if Y is N else Y or M;A,L,F,I,H=S.A;y=0
  for i in ae(R or I):
   S.m=i;x=S.x;l=S.n;E=n.a if hasattr(n,'a')else n;B=o(i)if d(o)else o;p,h=E[0]+B[0],E[1]+B[1];g=[p-l[0],h-l[1],z-l[2]];k=hypot(*g[:2])
   if T and S.k<T or W and W(i,g,k):return ac
   r,s,t,u=q(i,l,(p,h))if d(q)else q;b,c,e,f=x[3:7];v=H*(1 if r*b+s*c+t*e+u*f>=0 else-1);a=[(r*f-u*b-s*e+t*c)*v,(s*f-u*c-t*b+r*e)*v,(t*f-u*e-r*c+s*b)*v]
   if af(map(ai,g))<L and af(map(ai,a))<bc:y+=1
   if i==6 and w==aK and Q==bo and S.k>.043:U=22
   if Z:
    if Z(i,g,k):return N
   elif y>U or w==aj and i>=14 and af(map(ai,g))<1.1:return N
   if O and k>2.7:g[0]*=2.7/k;g[1]*=2.7/k
   P=A if S.F==1 else A*.65;D=F+.11*(S.F!=1);m=[P*g[j]+D*am*(S.L[j]-x[j])for j in ae(3)]
   if Q is N:m[2]=af(m[2],-.34)
   C=ah(S.F,X(l)if d(X)else X);yield[ah(C,af(-C,h))for h in m+a]+[1 if V else-1]
  return N
 def P(S,h,b,m,l=3):
  g=S.i;p=M
  for j in ae(l):
   if p is not M:S.ab+=1;yield from S.ak(h,p,j)
   for _ in ae(10):
    p=m(j);z=p.d[2];q=p.d[:2];f=p.w or p.q
    if(yield from S.af(h,p,j)):break
   else:S.b=aJ;return ac
   yield from g(aK,h,q,z,p.q,N,p.b,Z=(lambda i,d,e:i>=p.b)if p.a else M,Q=bo if p.f else ac)
   if p.g:yield from g(bq,h,p.g[:2],p.g[2],p.q,N)
   n=yield from S.ai(h,b,p)
   if not n or S.k<p.k:continue
   c=p.j[:2]
   if S.k<p.n:c=J.add(c,p.p)
   if p.s:yield from g(bq,b,p.s,p.c,p.q,N)
   for _ in ae(5):
    if not(yield from g(a,b,c,p.c,f,N,Y=b,T=p.k,X=.81 if p.a else 1,O=p.a,R=90 if p.a else M,Z=(lambda i,d,e:e<.6 and not S.j)if p.a else M)):break
    k=yield from g(aj,b,c,p.j[2],f,N,2,Y=b,T=p.k,X=.8 if p.a else 1,R=32,W=lambda i,d,e:(p.a or getattr(b,'k',0))and e>3.5 or S.j,Z=(lambda i,d,e:d[2]>-.5 and e<.7)if p.a else M)
    if not k:
     if S.k<p.k:break
     yield from g(br,S.n[:2],u,p.c,f,N,R=10,Y=b);continue
    yield from g(aR,b,c,p.j[2],f,ac,p.l,Z=(lambda i,d,e:i>=p.l)if p.a else M)
    if p.m!=u:
     def o(i):return c[0]+p.m[0]*sin(i*.84),c[1]+p.m[1]*sin(i*1.17)
     yield from g('loosen',b,o,p.j[2]+.4,f,R=8,U=9)
    if p.a:yield from g(r,S.n[:2],u,p.c,f,R=32,Z=lambda i,d,e:d[2]<.9 and i>=p.t)
    else:yield from g(r,b,c,p.c,f)
    return N
  S.b=aJ;return ac
 def af(S,b,p,f):c=p.d[:2];yield from S.i(A,b,p.e[:2]if p.e else c,p.o,p.q,Y=N);return(yield from S.i(C,b,c,p.d[2],p.q,U=3,Y=N,Q=p.r,W=lambda i,d,e:i>=2 and e>(2.15 if p.r else 3.8)))
 def ai(S,c,a,p):return(yield from S.i(aD,c,p.e[:2]if p.e else p.d[:2],p.e[2]if p.e else p.c,p.q,N,Y=a))
 def ak(S,c,a,d):yield from S.i(t,c,a.d[:2],a.o+3,a.q,Y=N,U=4)
def n(e,f):a,b,c,d=e[3:7];R=L([[1-2*(b*b+c*c),2*(a*b-c*d),2*(a*c+b*d)],[2*(a*b+c*d),1-2*(a*a+c*c),2*(b*c-a*d)],[2*(a*c-b*d),2*(b*c+a*d),1-2*(a*a+b*b)]]);g=e[:3]-[0,0,f]+R@L([.05,0,-.097]);return R,g
def bD(b):global B;a=lzma.decompress(b);B=a[56544:];q=k(a[:56544],R).reshape(6,-1).T.copy();q[:,3]+=q[:,4];q[:,5]+=q[:,4];return q.tobytes()
def ak(k):return[(h,x*.5-48,y*.5-48,z*.5)for h,x,y,z in(B[66+4*m:70+4*m]for m in ae(B[k],B[k+1]))]
def aG(k):return[G[36],G[37],G[38],G[39]][(9<k<20)+2*(33<k<39)+3*(k==39)]
def bh(k,C):
 t=(9<k<20)+2*(33<k<39)+3*(k==39);f=lambda j:C[6253+6144*(j//16)+36*(j%16)];p=390+24*t
 if sum(f(B[i+896])>f(sum(B[p:i+1]))for i in ae(p,p+24))<14:return[]
 E=33<k<38 or sum(ai(2*C[i]-C[i-3]-C[i+3])>1 for i in ae(800,195800,151))<205 or ba(C[::135])[145]>58+40*(t==1);Y,Z,ab,V,U,aa=G[40]if E else G[41];a,b,c,d=aG(k)
 if not E:C=C.translate(bytes(ag(aO*(i/aO)**.62)for i in ae(256)))
 W=bytes(af(0,ah(9,i+3))if E else 9*(i>8)for i in ae(-aO,256));D=b''.join(C[i:i+3]*64+C[i:i+768]+C[i+765:i+768]*64 for i in ae(0,196608,768));D=D[:1152]*64+D+D[-1152:]*64;I=[]
 for h,x,y,z in ak(k):
  s=be/((a-x)*d+(b-z)*c);u=ad+s*y;v=ad+s*((b-z)*d-(a-x)*c);L=t==1 and not I;M=[];P=lambda v:ag(ad+be*((b-z)*d-(a-v)*c)/((a-v)*d+(b-z)*c));H=aP(8*s)
  for w in ae(P(-26),P(23))if L else ae(ag(v)-H,ag(v)+H+1):
   m=(w-v)/(s*(c+d*(w-ad)/be));F=1/s-m*d/be;r=(1/F if L else s)*B[41+h]/8;N=486+32*h;Q=[3*(384*ag((i//27-4)*r)+ag((i//3%9-4)*r))+i%3 for j in ae(N,N+32)for i in(B[j+896],sum(B[N:j+1]))];X=[*zip(Q[::2],Q[1::2])]
   for q in ae(ag(ad-31/F),ag(ad+12/F))if L else ae(ag(u)-H,ag(u)+H+1):A=(q-ad)*F-y;g=73920+1152*w+3*q;n=sum(W[D[g+e]-D[g+f]+aO]for e,f in X)/288;M.append((n-Y*ah(32-8*L,m*m+A*A),n,m,A))
  l,n,S,T=af(M);m=A=R=0
  for o,_,e,j in M:w=exp(Z*(o-l)-ab*((e-S)**2+(j-T)**2));m+=w*e;A+=w*j;R+=w
  w=ah(1,af(0,V*n-U))/R;O=(m*m+A*A)*w*w
  if(t==1 or 33<k<37 and aH(I)==2)and(n<aa or O<2):w=0
  if not E and O<6:w*=.65
  if h in G[42]:w*=.85 if n>.66 and(m*m+A*A)*w*w>1 else 0
  I.append((m*w,A*w))
 return I
def bC(l,x):
 l=' '.join(re.findall(bR,l.lower())).replace(G[1],G[2]).replace(G[3],aL).replace(G[4],'bbq');a=lambda s:re.search(s,l)
 if x[2]<.47:
  for i,s in E(G[5].split()):
   if a(s):return i+10
  return 19
 C=a(G[6])
 if x[2]<.91:
  if a('butter'):return 36
  if a(G[7]):return 34 if C else 35
  return 38 if a(G[8])else 37
 if a(G[9]):return 39
 if a(G[10])and(a(G[11])or not a(G[12])):return 32
 if a(G[13]):return 33 if a(G[14])else 30
 A=a(G[15])
 if a(G[16]):return 28 if A and not a(G[17])else 27
 if C:return 26
 P=a(G[18]);F=a(G[19]);D=not a(G[20])
 if a(G[21]):
  if D:return 20
  if a(G[22]):return 31
  return 2 if P else 21
 if P and D and(F or a(G[23])):return 22
 if F and D:return 29
 if a(G[24]):return 0
 if a(G[25])and not(A or F or a(G[26])):return 1
 N=a(G[27])
 if a(G[28]):return 3 if N else 6
 if a(G[29]):return 5 if N else 7
 if F:return 8 if P else 24
 if A:return 9 if P else 25
 return 4 if N else 23
e=G[43];bj=G[44]
class bg:
 def __init__(S,p,h,l,i,k):
  S.a=U(p[:2],Q);S.d=S.a.copy();S.h=h;a,b,c,d=l;f=be/((a-p[0])*d+(b-p[2])*c);u=ad+f*p[1];v=ad+f*((b-p[2])*d-(a-p[0])*c);S.p=lambda j,g:(g/f/(c+d*(v+g-ad)/be),(u+j-ad)*(1/f-d*(g/f)/(c+d*(v+g-ad)/be)/be)-p[1]);S.u=ag(u);S.v=ag(v);S.m=i;S.e=af(5,ag(f*(4.3 if h in(4,14)else 3.2)));S.n=ag(22*f);S.l=k and h not in G[42]and S.u>S.e and S.u+S.e<aO and S.v>S.e and S.v+S.e<aO;S.c=M;S.k=0;S.f=S.g(i)if h==14 and S.l else M
  if S.f and q(S.f,(S.u,S.v))>S.e:S.f=M
 def g(S,j):
  r,g,b=bu(j.astype(J.int16));d=R((r+b>2*g+8)&(r>g+9));d=au(d,bx,a_((5,5),X));i,_=at(d,ar,K.CHAIN_APPROX_NONE);w=S.e;e=[]
  for c in i:
   x,y,h,f=K.boundingRect(c)
   if 2.38*w<h<3.74*w and 1.54*w<f<3.2*w and by(c)>.58*h*f:
    p=K.fitEllipse(c)[0]
    if q(p,(S.u,S.v))<S.n:e.append(p)
  return ah(e,key=lambda p:q(p,(S.u,S.v)))if e else M
 def j(S,k):
  if not S.l:return
  u,v,w,s=S.u,S.v,S.e,S.n
  if S.f:
   e=S.g(k)
   if e:
    p=S.d+S.p(e[0]-S.f[0],e[1]-S.f[1])
    if S.c is not M and q(p,S.c)<2.65 and q(p,S.a)>.93:S.a[:]=p;S.k+=1
    S.c=p
   return
  c=S.m[v-w:v+w+1,u-w:u+w+1];f=af(0,u-s-w);g=af(0,v-s-w);o=k[g:v+s+w+1,f:u+s+w+1];b=bf(o,c,K.TM_SQDIFF)
  if S.h==14:m,l=J.ogrid[:b.shape[0],:b.shape[1]];h=((f+w+l-u)**2+bd*(g+w+m-v)**2)*(22/s)**2;b=b/c.size;_,_,(i,j),_=bB(b+J.where(h<17**2,.68*h,1000000.));d=b[j,i]*c.size
  else:d,_,(i,j),_=bB(b)
  if d>c.size*(32 if S.h in(4,14)else 20)**2:S.c=M;return
  x=i+f+w;y=j+g+w;p=S.d+S.p(x-u,y-v)
  if q(p,S.a)>(8 if S.k else 17 if S.h==14 else 18):return
  if q(p,S.a)<1.65:S.c=M;return
  n=S.m[y-w:y+w+1,x-w:x+w+1]
  if q(p,S.d)>1 and K.norm(n,c,K.NORM_L2SQR)<af(d*1.7,c.size*26**2):return
  if S.c is not M and q(S.c,p)<1.55:S.a[:]=p;S.k+=1
  S.c=p
class p(bA):
 def __init__(S,x,b):super().__init__(x);S.O=b;S.j=0
 def aj(S,f,*j):
  c=2 if S.x[2]>.91 else 1;e=l(f,c)if S.x[0]>-.266 else.0
  def i(z):h=.058 if c==1 or z<am else.245 if z>112 else.181;x,y=L([[-1,-1,1,1],[-1,1,-1,1]])*.24;g=lambda a:(J.stack(T(c,x,y,h,a),1)-bc)/bd;return K.getPerspectiveTransform(g(e),g(0))
  S.d,S.e=S.O(f,i if e else M);d=S.d[0];S.a=v(t.b for t in S.d);S.c=0
  if S.a[0]in(s,w,D)or S.a[-1]in(s,w):S.A=G[45]
  if S.a==(bI,aL):S.c=.006
  if S.a[-1]==w:S.c=.012
  if S.a[:2]==(bo,D):
   if d.z>110 or d.z==96:S.A=G[46]
   elif d.z>am:S.A=G[45]
 def want_rgb(S):w=S.B;return not S.o or S.want_wrist()or w is not M and w.l and(not S.o%3 or S.b in(C,a)and w.h in(4,14))
 def want_wrist(S):return S.B is not M and S.B.b in(bn,bH)and S.x[2]<.75 and(S.b in(A,t)and S.m%3==1 or S.b==C and S.m==0)
 def Z(S,b,c,d):
  w=S.B
  if w is M:return
  if w.b not in(bn,bH)or S.x[2]>.75:w.j(aY(b,w.o,G[47])if w.o is not M else b)
  elif c is not M:S.p(w,c,d)
 @staticmethod
 def p(w,j,l):
  R,o=n(l,bK);z,m,g,h=G[48]if w.b==bn else G[49]
  if o[2]<z+.1:return
  a=av*m/(o[2]-z);i=O(aM(j,aq),(3,3),.65);e=K.HoughCircles(i,K.HOUGH_GRADIENT,1.2,41,param1=90,param2=33,minRadius=af(18,aP(a-7)),maxRadius=aP(a+8))
  if e is M:return
  b=[]
  for u,v,r in e[0]:
   c=R@[(ad-v)/av,(u-ad)/av,1.]
   if c[2]>-.78:continue
   k=(o+(z-o[2])/c[2]*c)[:2];f=am*(k+[g,h]);d=q(f,w.a)
   if d<7.5:b.append((d+.32*ai(r-a),f))
  if not b:return
  p=ah(b,key=lambda x:x[0])[1]
  if q(p,w.a)<2.2 or w.c is not M and q(w.c,p)<.95:
   if q(p,w.a)>.38:w.a[:]=p;w.k+=1
  w.c=p
 def action(S,im,x,wrist,pose):
  if S.o==1 and S.c and bp(ai(x[:3]-S.L[:3]))>S.c:S.F=.82
  return super().action(im,x,wrist,pose)
 def f(S,a):g=S.i;yield from g(A,a,u,103,Y=N);yield from g(f,a,u,93,U=3);yield from g('pinch',a,u,93,aw,N,8);yield from g('turn',a,u,93,m(70),N,5);yield from g(aR,a,u,93,m(70),ac,5);yield from g(r,a,u,107)
 def l(S,a,b):
  g=S.i;h=109 if b else 102;q=bj if b else e;yield from g(A,a,(0,26),h+8,q,Y=N);yield from g(f,a,(0,24),h,q);yield from g('hook',a,(0,10),h,q,ac,3);yield from g('pinch',a,(0,10),h,q,N,9);c=25.65 if b else 28;yield from g('pull',a,(0,c),h,q,N,2)
  if b:yield from g(aR,a,(0,c),h,q,ac,7);yield from g(r,a,(0,c+3),h+11,q)
 def s(S,a):g=S.i;q=m(90);c=-5,21;yield from g(A,a,u,101,q,Y=N);yield from g(f,a,(0,1),91.1,q,ac,2);y=c[1]+1.2;b=ah(6,af(4.5,a.a[0]));yield from g('slide',(b+1,y),u,91.1,q,ac,4,R=af(32,ag((y-a.a[1])*1.29)));yield from g(aD,(b+1,y),u,98,q);d=b+10,y;yield from g(A,d,u,98);yield from g(f,d,u,90.5,U=2);e=c[0]+2.3,y;yield from g('slide',e,u,90.5,U=4);yield from g(r,e,u,103)
 def g(S,i,g,l):
  x,y=i.d;f=g.b;z=i.z;q=j=aw;h=d=M
  if f==s:return o(G[50],G[51],105,102,m(-90),f=N)
  if z>am and z<110:return o(G[52],G[53],121,122,m(70),m(75),f=N)
  k=y>13 and(x>-14 or z>94);a,b=(0,-4.6)if k else(0,4.8);c=z-.5 if z<95 else z;e=bd if y>26 and x>-12 else 0,b,94
  if x>9 and y<2:q=G[54];c+=.3
  if x<-23:a,b,c=1,3.8,z-1.2
  if z>110:d,h=G[55]
  elif z==96:d=105.5
  if g.d[1]<12:b=5;e=0,5,94
  if f=='hob':e,d=G[56]
  if f=='surface':e,d=G[57]
  if l:b*=.88
  return o((a,b,c),e,d or c+11,h or c+10,q,j,f=N,r=c<94)
 def y(S,f,d,c,i):
  a,b=f.b,d.b
  if a==bo:return S.g(f,d,c)
  if a=='box':e=2 if S.e and not c else 0;return o((e,.35,91),(.5+e,0,97),105,101,m(25 if e else 0))
  if a=='bottle':
   q=G[58]
   if b=='rack':return o((-2*aB(c),0,98),G[59],126,108,q,m(90))
   return o(G[60],G[61],129,111,q if c else aw)
  if a==bI:g=d.d[1]<0;q=G[62]if g else G[63];j=[G[64],G[65]][i]if g else G[66];return o((-1,-5-2.3*aB(c),101),j,112,111,q)
  if b==w:k=G[67]if f.a[0]<-2.25 else M;return o((-.6,-4.85-2.3*aB(c),98.5),G[68],106,108.5,G[69],s=k)
  if a==bn:
   if d.d[1]<-12:return o(G[70],G[71],62,61,n=.021,p=G[72])
   return o(G[73],G[74],62,61,m(-25))
  if a==bH:return o((0,6,52),G[75],63,62,n=bG,p=(0,1.35))
  if a=='pack':return o((0,0,45),G[76],56,55)
  if a=='book':return o((0,0,99),G[77],130,109,m(-23),m(-90))
  raise ValueError((a,b))
 def r(S,e,j,l):g=e.a[1]-j.a[1]<22.4;d,i,a,b,z=G[78]if g else G[79];c,s,*_=m(d);f,h,*_=m(i);q=c*f,s*f,c*h,s*h;return o((a,b,z),(a,15.2+b,114),121,am,q,m(d),f=N,l=6,g=(a,b+2,99),e=G[80])
 def t(S,b):
  g=S.i;yield from g('exit',b,(0,-24),105,G[69]);c=G[81];yield from g(A,b,(-7,-27),121,V=N);yield from g(bq,b,c,121,V=N);yield from g('contact',b,c,108,V=N)
  for a in J.linspace(0,1,5)[1:]:yield from g('swing',b,(-29+30*ah(1,1.42*a),-24+17*a**4),108,V=N)
  yield from g(aK,b,(1,-7),108,V=N,U=5)
 def al(S):
  g=S.i;v=S.d;p=v[0]
  if aH(v)==1:
   if p.b==s:yield from S.l(p,ac)
   if p.b==aL:yield from S.f(p)
   if p.b==D:yield from S.s(p)
   return
  q=v[1]
  if S.a==(bI,aL):yield from S.f(q)
  if q.b==s and q.z>104:yield from S.l(q,N);yield from S.P(p,q,lambda n:S.r(p,q,n));return
  for i,(d,c)in E(zip(v[:aH(v)//2],v[aH(v)//2:])if aH(v)==4 else[(o,v[-1])for o in v[:-1]]):
   if not(yield from S.P(d,c,lambda n:S.y(d,c,n,i))):return
  if q.b==w:yield from S.t(q)
  if q.b==s:b=G[82];yield from g(A,q,(-2,-31),104,b,N);yield from g(f,q,(-2,-30),95.5,b,N,3);yield from g('push',q,(-2,-1),95.5,b,N,5)
h=G[30].split();z=G[31].split()
def c(raw):
 b={};p=0
 for e,d in E((h,z)):
  for c in d:f=104 if c==F else 76;n=f*6*6;a=k(raw[p:p+n],R).reshape(6,f,6);p+=n;g=(a[:,:,:3].astype(L)-L([128,128,16]))*.001;b[e,c]=g,a[:,:,3:].copy()
 for e,d in E((h,z)):
  for c in d:a=k(raw[p:p+672],R).reshape(112,6);p+=672;b[e,c,aQ]=(a[:,:3].astype(L)-L([128,128,16]))*.001,a[:,3:].copy()
 for n in h:b.setdefault((1,n),b[0,n]);b.setdefault((1,n,aQ),b[0,n,aQ])
 assert p==aH(raw);return b
def ao(c,d,a,e,f,b):x,y=J.meshgrid(I(c,d,a),I(e,f,b));return J.stack((x.ravel(),y.ravel()),axis=1).astype(L)
def T(g,X,Y,Z,b=0):
 if b:d,e=V(b),W(b);X,Y=d*X+e*Y,d*Y-e*X
 a,h=G[83][g];c,s=G[84]if g==2 else G[85];f=463.529/(c*(a-X)+s*(h-Z));return 191.5+Y*f,191.5+((h-Z)*c-(a-X)*s)*f
def l(n,o=0):
 y,x=J.mgrid[-.9:.9:aI,-.9:.5:aI].astype(aN);u,v=T(o,x,y,0);w=(u>8)&(u<376)&(v>8)&(v<376);e=o==2;l=M
 if o:
  F=ap(n,(u-bc)/bd,(v-bc)/bd,P);r,g,b=bu(F.astype(aN));H=(r>114)&(r<247)if e else(r<139)&(r>52);m=R(w&(r-b>14)&(r-b<62)&(g>b)&(g-b<33)&H);f=K.erode(m,a_((11,11),X))*al(g-O(g,(17,17),3),-4,4);q=K.dft(f,flags=K.DFT_COMPLEX_OUTPUT);c=K.idft(K.mulSpectrums(q,q,0,conjB=N),flags=K.DFT_REAL_OUTPUT);a=aU(I(-30,30.1,.5,dtype=aN)[:,M]);t=I(7,25,dtype=aN)[M,:];A,B=(J.cos(a),-J.sin(a))if e else(J.sin(a),J.cos(a));s=ap(c,A*t,B*t,P,borderMode=K.BORDER_WRAP).mean(1);d=Q(a[s.argmax(),0])+(bF if e else.009)
  if not e:return d if ai(d)>.029 and s.max()>.15*c[0,0]else.0
  if s.max()>.08*c[0,0]:l=-bP(d)
 D=aM(n if e else O(n,(7,7),1.2),aq);z=ap(D,(u-bc)/bd,(v-bc)/bd,P);C=K.Canny(z,22,52)*w if e else K.Canny(z,14,29)*w;h=K.HoughLinesP(C,1,J.pi/360,18 if e else 46,minLineLength=30 if e else 48,maxLineGap=5 if e else 7)
 if h is M:return.0
 x,y,p,q=h[:,0].T;a=(bP(J.arctan2(q-y,p-x))+45)%90-45;E=bs(q-y,p-x);k=I(-30,30.1,bc);j=(an(-(a-k[:,M])**2/1.4)*E**1.8).sum(1)
 if e and l is not M:j=(j+3000)*an(-(k-l)**2/8);i=k[j.argmax()];return Q(aU(-i))if ai(i)>2.3 else.0
 i=k[j.argmax()]
 if e and(ai(i)<3 or ai(i)>26):return.0
 return Q(aU(-i))if ai(i)>1 and j.max()>12500 else.0
def aW(f,d,b,h,n,e=0):
 x,y=h.T
 if b==F:g=(x>-.08).astype(bt)+(x>.08).astype(bt);j=g*2+(y>.195)
 else:j=(x>-.018).astype(bt)*3+(y>-.114)+(y>.069)
 q,c=f[d,b];a=q[:,:n][j];u,v=T(d,x[:,M]+a[:,:,0],y[:,M]+a[:,:,1],a[:,:,2],e);return u,v,c[:,:n][j]
class aF:
 def __init__(S,b,c):S.c=c;S.a=b;S.b=.0;S.g={};S.o=ao(-.16,.161,ax,-.16,.161,ax);S.m=ao(-bE,.0141,aA,-bE,.0141,aA);S.n=R(J.rint(aO/(1+(I(256)/23.)**2)))
 def e(S,y,l=M,A=M,H=M,z=M):
  h=bE if y else z or.041
  if A is M:e=ao(-.36,.361,aI,-.4,.401,aI);u,v=T(S.c,e[:,0],e[:,1],h,S.b);s=G[86];x=S.d
  else:e=ao(-.22,.221,aI,-.22,.221,aI)+L(l);R,o=S.l(H);n=e@R[:2]-o@R+h*R[2];f=av/Z(.02,n[:,2]);u,v=ad+n[:,1]*f,ad-n[:,0]*f;s=G[87];x=O(A,(5,5),1.)
  m=ap(x,u.reshape(s).astype(aN),v.reshape(s).astype(aN),P);r,g,b=bu(m.astype(aN));X,Y=J.mgrid[-21:22,-21:22]*aI;d=bs(X,Y)
  def i(a,b):q=L((d>a)&(d<b));return q/q.sum()
  def t(D,k):return K.filter2D(D,-1,k,borderType=aX).ravel()
  if y:p=al((ay(r-g,r+b-2*g)-6)/11,0,1);c=t(p,i(.049,.066)-.64*i(0,.041)-.4*i(.076,.085))
  else:
   E=al((g-r+4)/6,0,1)*al((12-bL(g-b))/7,0,1)*(g>42);c=t(E,i(.001,.044)-.73*i(.059,.078));I=an(-((d-.047-.16*Y)/bk)**2)*al(.54+Y*10,.12,1.1);B=L(bc*an(-(d/.02)**2)-I);F=bf(J.pad((r+g+b)/3,21,'edge'),B,K.TM_CCOEFF_NORMED).ravel();c=.27*c+1.02*F
   if S.c==2:p=al((r-g-6)/8,0,1);c-=.65*t(p,i(.007,.051));C=aC((e-l)**2,axis=1);c-=ay(.8,C*50)
  if l is not M:c+=bm*an(-aC((e-l)**2,axis=1)/.0035)
  k=c.argmax();w=an(72*(c-c[k])-aC((e-e[k])**2,axis=1)/7e-05);return aT(e,axis=0,weights=w).astype(Q),Q(c[k])
 def r(S,b):
  if b not in S.g:
   c=ao(-.29,.293,ax,-.36,.361,ax)
   if b==F:c=ao(-.29,.294,.008,-.34,.351,.008)
   S.g[b]=c,aW(S.a,S.c,b,c,32,S.b)
  return S.g[b]
 def k(S,d):u,v,c=d;f=ap(S.d,u,v,P,borderMode=aX,borderValue=G[88]);a=K.absdiff(f,c);e=K.max(K.max(a[:,:,0],a[:,:,1]),a[:,:,2]);return K.reduce(bN(e,S.n),1,K.REDUCE_AVG,dtype=K.CV_32F).ravel()/255.
 def j(S,a):S.d=O(a,(5,5),1.)
 def l(S,a):return n(a,bK*S.c)
 def s(S,D,B,c):
  R,o=S.l(B);z=ao(-.17,.171,aA,-.17,.171,aA);i=(z+c)@R[:2]-o@R+bG*R[2];f=av/Z(.02,i[:,2]);u,v=(ad+i[:,1]*f).reshape(171,171),(ad-i[:,0]*f).reshape(171,171);s=ap(D,u.astype(aN),v.astype(aN),P,borderValue=(aO,)*3);r=(aM(s,aq)<143)&(v<202)&(v>2)&(u>2)&(u<253);t=au(r.astype(X),K.MORPH_OPEN,a_((3,3),X));y,_=at(t,ar,aE);k=[];m=bM(s,axis=2)>42;m=au((m&r).astype(X),bx,a_((3,3),X));A,_=at(m,ar,aE)
  for l,j in[(p,ac)for p in y]+[(p,N)for p in A]:
   w,(e,g),a=K.minAreaRect(l);h,n=ba([e*aA,g*aA],reverse=N);b=c+(U(w)-85)*aA
   if j:
    if not(.066<h<.128 and.031<n<.067 and Y(b-c)<.076):continue
   elif not(.094<h<.18 and.027<n<.077 and Y(b-c)<.105):continue
   if by(l)<e*g*.49:continue
   a=H.radians(a if e>=g else a-90);a=(a+bv/2)%bv-bv/2;q=U([V(a),W(a)]);d=K.moments(l);x=c+(U([d['m10'],d['m01']])/d['m00']-85)*aA;b+=q*al((x-b)@q,-bk,bk);k.append((Y(b-c)+ai(h-.14)+.18*j,b,a,n,j))
  return ah(k,key=lambda a:a[0])[1:]if k else M
 def p(S,j,d,y,x):
  R,r=S.l(x);z,l=S.a[S.c,j,aQ];o=z@R
  def k(b,n):v=(b.astype(L)@R[:2]-L(r)@R)[:,M,:]+o[M,:n];f=av/Z(.025,v[:,:,2]);u,t=ad+v[:,:,1]*f,ad-v[:,:,0]*f;m=J.broadcast_to(l[M,:n],v.shape);return S.k((u,t,m))
  p=S.d;S.d=O(y,(3,3),.75);e=S.o+d.astype(L);i=k(e,40)-ay(.17,((e-d)**2).sum(1)*9);h=[d]
  for _ in ae(3):q=e[i.argmax()];h.append(q);i[((e-q)**2).sum(axis=1)<.0009]=-1
  b=aS(h,dtype=L)[:,M,:]+S.m;b=b.reshape(-1,2);s=k(b,112);S.d=p;f=S.k(aW(S.a,S.c,j,b,1000,S.b));g=s+.3*f-ay(.12,((b-d)**2).sum(1)*8);c=aP(g.argmax());w=an((g-g[c])*55-aC((b-b[c])**2,axis=1)/4.8e-05);return aT(b,axis=0,weights=w),Q(s[c]),Q(f[c])
 def f(S,g,h=M):
  f,k=S.r(g);d=S.k(k)
  if h is not M:d+=.062*an(-aC((f-h)**2,axis=1)/bJ)
  j=[]
  for i in ae(4):q=f[d.argmax()];j.append(q);d[((f-q)**2).sum(axis=1)<.0009]=-2
  c=(aS(j)[:,M,:]+S.m).reshape(-1,2);b=S.k(aW(S.a,S.c,g,c,1000,S.b));e=aP(b.argmax());w=an((b-b[e])*78-aC((c-c[e])**2,axis=1)/4.5e-05);return aT(c,axis=0,weights=w).astype(Q),Q(b[e])
def Y(v):return H.hypot(*v)
def g(a):a=a.lower().replace(' ','_');return ba((p for p in h[:-1]if p in a),key=a.index)
class j(bA):
 def __init__(S,d,x,c,b):super().__init__(x);S.K=d;S.O=b;S.A=G[89];S.c=aP(x[2]>.48);S.H=bK*S.c;S.N=aF(c,S.c);S.C=0;S.t=S.ap=S.ao=0;S.j=S.M=0;S.Q=M;S.S={};S.E={n:M for n in h[:-1]if S.am(n)>bb};S.an()
 def am(S,b):return Q(S.N.a[S.c,b][0][:,:,2].max())
 def an(S):S.r,S.w=S.K[S.C];S.g=S.r==i;S.s=S.w==D;S.ad=b(a=J.zeros(2));S.ah=b(a=J.zeros(2));S.V=S.p=S.l=S.J=M;S.ae=ac;S.f=M;S.X=0;S.e=.045 if S.g else S.am(S.r);S.y=.021 if S.g else af(ax,ah(.104,S.e*.675));S.ag=af(.242,S.y+.175);S.a=S._=M;S.d=S.S.get(S.w);S.ac=0;S.D=S.I=.0;S.W=[];S.j=S.M=0
 def aq(S):
  S.p=S.a.copy();S.l=M
  if S.g:return
  if S.R:
   if S.c and S.e<bb and S.a[1]<-.13:S.l=0,U([bk,0]),-.22
   return
  if S.e>.094 and S.f is M:return
  if S.e>bb and S.t==0 and S.f is M and Y(S.a-S.V)<bG:return
  for f in S.E:
   if S.r==f:continue
   A,q=S.N.f(f,S.E[f])
   if q>.67:S.E[f]=A
  k=[p for r,p in S.E.items()if p is not M and r!=S.r and.038<Y(p-S.a)<.153 and(S.am(r)>.094 or S.e<bb)];l=S.S.get(F)
  if l is not M and Y(l-S.a)<.205:k.extend(l+ao(-bm,.062,bm,-bm,.062,bm))
  if not k:return
  B=S.e<bb;g=0 if S.f is M else S.f
  if S.f is not M:i=[(a,d)for a in G[90]for d in G[91]]
  elif B:i=[(a,d)for a in G[92]for d in G[93]if ai(d)+bl*ai(H.tan(a))<bG]
  else:i=[(a,.0)for a in I(-7,8)*.214]
  e=M
  for z,n in i:
   a=g+z;c,s=V(a),W(a);u=n*U([V(g),W(g)]);q=(aS(k)-S.a-u)@U([[c,-s],[s,c]]);E=.034 if S.c else.033
   for v in[.0,.3,-.3]if S.c else[M]:
    def t(x,y,w,h):return J.min(bs(Z(0,bL(x)-w),Z(0,bL(y)-h)))-E
    x,y=q.T;j=v or.0;o=t(x+.02*j,ai(y)-.048,.012,bk);D=t(x+.075*j,y,.03,.087);C=ah(o,D);m=af(0,.008-C)+.6*af(0,-o)+.003*ai(z)+.12*ai(n)+.007*ai(j)
    if e is M or m<e[0]:e=m,(a,u,v)
  if e:S.l=e[1]
 def want_rgb(S):
  if S.b in(y,t,x,C):return N
  if S.b in(A,a,aj,br):return S.m%3==0
  return S.b in(aD,bO)and S.m%5==0
 def want_wrist(S):return not getattr(S,'R',ac)and S.b in(C,t,A,aj,a,x)and S.want_rgb()
 def action(S,rgb,x,wrist,pose):S.M=af(0,S.M-1);S.j=af(0,S.j-1);return super().action(rgb,x,wrist,pose)
 def aj(S,c,f,d):
  S.U=[];S.R=ac;S.N.b=l(c,S.c)
  if not S.c:
   e=J.median(c[-24:,:24],(0,1));b=L([172,164,156])/Z(e,1)
   if bp(ai(b-1))>.1 and bp(b)<2.3:S.Q=al(I(256)[:,M]*b,0,aO).astype(X).reshape(256,1,3)
  S.Z(c,f,d)
 def Z(S,b,c,h):
  f=b
  if S.Q is not M:
   b=bN(b,S.Q)
   if c is not M:c=bN(c,S.Q)
  if not S.R:
   S.ar(bS(b,G[94],interpolation=bw),c,h)
   if not S.o and all(d==F and o!=i for o,d in S.K)and(S.D<(.48 if S.I>.66 else.61)or S.I<.49 or bp(bM(b[::5,::5],axis=2))<12 or S.D<.64 and S.I<.6):S.R=N;S.U,_=S.O(f)
  if S.R:
   g=S.U[ah(S.C,aH(S.U)-2)];e=S.U[-1];b=f
   if S.b in(y,A,C,t):
    g.j(b);S.a=g.a*ax
    if S.V is M:S.V=S.a.copy()
    S.D=.75
   if S.b in(y,a,aj):
    if S.b==a:e.j(b)
    S.d=e.a*ax;S.I=.75
  if S.a is not M:S.ad.a[:]=am*S.a
  if S.d is not M:S.ah.a[:]=am*S.d;S.S[S.w]=S.d.copy()
 def ar(S,o,e,i):
  v=S.N;v.j(o)
  if S.b==y:
   if not S.o:
    for h in{g for _,g in S.K}|{F}:
     if h!=S.w:
      r,c=v.e(N)if h==D else v.f(h)
      if c>(.18 if h==D else.55):S.S[h]=r
   for k in S.E:
    if k==S.r:continue
    l,q=v.f(k)
    if q>.69:S.E[k]=l
  if S.b==x:
   if S.m>=9 and e is not M:S.Y=v.s(e,i,S.a)
   return
  if S.b in(y,t,A,C):
   if S.f is not M or S.c and S.b==C and i[2]-S.H<ah(S.e,.074):return
   if S.g:
    p,q=v.e(ac,S.a);p+=bl*p+[-.0007,.0015]
    if S.a is not M and q<.78 and Y(p-S.a)>.05:q=.0
   else:p,q=v.f(S.r,S.a)
   if not S.g and e is not M and S.a is not M and q<.79:
    w,a,f=v.p(S.r,S.a,e,i)
    if q>.39 and a>.24 and Y(p-w)<bl:p,q=.55*p+.45*w,af(.637,q)
    elif a>.61 and q<.6 or a>.64 and.68*a+.32*f>q-.02:p,q=w,af(.62,ah(.86,a))
   if ai(p[0])>.339 or ai(p[1])>.354:q=.0
   S.D=q;S.X=S.X+1 if q<.46 else 0;d=0 if S.a is M else Y(p-S.a)
   if q>.49 or S.a is M and q>.38:
    if S.a is M:S.V=p.copy();S.a=p
    elif d<(.012 if q>.83 else.023):S.a+=(p-S.a)*(.43 if q>.8 else.065)
    elif(q>.6 or S.W and Y(S.W[-1]-p)<bl and q>.54)and(d<.17 or q>.7):
     if d>.019:S.ap+=1
     S.l=M;S.p=M;S.a=p;S.j=6;S.M=4
    S.W=(S.W+[p])[-4:]
   if S.b!=y:return
  if S.s:
   p,s=v.e(N,S.d)
   if e is not M and S.d is not M and s<.55:
    w,a=v.e(N,S.d,e,i)
    if a>.26 and a>s-ax:p,s=w,a
   q=ah(1,.39+.88*s)if s>.125 else 0
  else:p,q=v.f(S.w,S.d)
  if not S.s and e is not M and S.d is not M and q<.63:
   w,a,f=v.p(S.w,S.d,e,i);n=S.c and q<.38 and a>(.236 if S.C and w[0]>.205 and q<.28 else.31)and w[0]>.155 and w[1]>.13 and Y(w-S.d)<.175
   if n or a>(.41 if S.c else.47)and q<.51 or a>.56 and.72*a+.28*f>q:p,q=w,af(.48,ah(.86,a))
  S.I=q;d=0 if S.d is M else Y(p-S.d);m=S._ is not M and Y(p-S._)<bF;S.ac=S.ac+1 if m else 0;S._=p;j=S.ac>=1
  if S.C and S.d is not M and j and.064<d<.194 and q>.315 and ai(p[1]-S.d[1])<.074:q=af(q,.55)
  if S.s and d>.2 and q<.78:return
  if d>.098 and q<.7 and not(j and q>.42 and d<.206):return
  if q<.67 and d>bF and S.b==aj and(not j or q<.45):return
  if q>.45 or S.d is M and q>.31 or S.c and j and q>.377 and d<.105:
   if S.d is M:S.d=p
   elif d<(.03 if S.b==aj else.016):S.d+=(p-S.d)*(.68 if q>.66 else.08)
   else:
    if d>.019:S.ao+=1
    S.d=p;S.j=5
 def G(S,i,x,w):
  f=x*ax;y=J.multiply(w,ax);b=.0;e=S.b in(A,C,aK,aD);g=af(f[0],ah(y[0],f[0]+.036))+.6*f[1]**2;d=.0 if S.c else ah(.43,af(.0,(g-.113)*4.6))
  if not S.c and S.f is M and S.e>.075 and g>.225:d+=ah(.278,5.3*(g-.225))
  if S.f is not M:
   b=S.f
   if not e:b=H.copysign(.74,S.f)
  elif S.t and e:b+=G[95][ah(S.t-1,2)]
  c=.0;j=e
  if S.J is not M and S.t and j:
   u,o=S.J
   if S.f is not M:c,d=G[96][ah(S.t-1,2)]
   elif S.e<bb and S.t>=3:b=.49*u*o;c=-.22*u;d=-.18*o
  if S.l is not M and j:
   b,_,p=S.l;c=.0
   if p is not M:d=p
  n,v=V(b*.5),W(b*.5);m,q=V(d*.5),W(d*.5);r,s,t,h=n*m,v*m,n*q,-v*q
  if c:k,l=V(.5*c),W(.5*c);r,s,t,h=k*r+l*h,k*s-l*t,k*t+l*s,k*h-l*r
  return r,s,t,h
 def at(S,k):
  S.t=k
  if S.p is M and S.a is not M and not S.j:S.aq()
  c=u
  if S.g:c=0,4.75
  elif S.l is not M:c=S.l[1]*am
  elif S.J is not M and S.e<bb and k>=3:c=1.8*S.J[1],.0
  g=S.y;d=S.e>.125 and S.f is M;m=sum(l==S.w for _,l in S.K)>1;n=0 if not m else-2.8 if not S.C else 2.8;f=bE if S.s else.135;e=f+g*(1 if S.s else.76)+(bl if d and not S.s else 0);h=ac
  if S.g:e=f+bF
  if d and not S.s:
   j=S.N.a[S.c,S.r,aQ][0];h=bM(j[j[:,2]>S.e-.019,1])>.042
   if h:e=f+.3*g
  b=S.H;i=(b+S.ag)*am;return o((*c,(g+b)*am),(0,n+(3.65 if S.g else 0),(e+b)*am),i,i,S.G,k=bJ if S.g else.005,b=11,l=10,a=N,t=19 if d else 0,m=(.8,bd if h else.45)if d and not S.s else u)
 def af(S,c,b,o):
  g=S.i;z=b.o;h=b.d[:2]
  def f():return S.X>=2 and not(S.ae or S.c)and S.e>.096
  if f():
   S.ae=N;S.Y=M;yield from g(x,c,(-7.3,0),29.1,S.G,U=16,R=15,Y=N)
   if S.Y is not M:S.p=S.l=M;S.a,S.f,p,m=S.Y;S.y=.044 if m else af(.016,ah(.028,p*.4));S.ad.a[:]=am*S.a
   return ac
  if S.M and S.n[2]<am*(S.H+S.e+.065):yield from g(br,S.n[:2],u,z,S.G,R=4)
  l=yield from g(A,c,h,z,S.G,Y=N,R=60,Z=lambda i,d,e:e<.6 and d[2]<1 and not S.j,W=lambda i,d,e:f())
  if not l or S.p is M or Y(S.p-S.a)>.032:S.p=M;return ac
  def k(i,d,j):
   if j>3.1 or S.j or f():return N
   if i>=25 and d[2]<-4.4 and(S.f is not M or o>=2):S.J=1 if S.x[7]<-S.x[8]else-1,1 if S.x[0]>S.a[0]else-1
   return ac
  return(yield from g(C,c,h,b.d[2],S.G,Y=N,R=33,W=k,Z=lambda i,d,e:ai(d[2])<.37 and e<.5,X=lambda n:(.37 if S.g else.63)if n[2]<am*(S.H+S.e+.091)else 1))
 def ai(S,b,g,p):
  c=b.a[0]>21.8 and not S.c;z=ah(p.c,19.1+42*S.y)if c else p.c;f=yield from S.i(aD,b,p.d[:2],z,p.q,N,X=.72,R=45,T=p.k,Z=lambda i,d,e:d[2]<.7 and i>5,Y=g)
  if f and c:yield from S.i('exit',(13.5,b.a[1]),u,z,p.q,N,X=.76,R=36)
  return f
 def ak(S,c,p,f):
  S.p=S.l=M;S.ae=ac
  if S.f is not M:S.f=M;S.y=af(ax,ah(.104,S.e*.675))
  yield from S.i(bO,S.n[:2],u,p.c,p.q,R=35,Z=lambda i,d,e:d[2]<.8);b=4 if S.a[1]<-.05 else-16;yield from S.i(t,(-12,b),u,p.c,p.q,Y=c,R=17,Z=lambda i,d,e:i>=5 and S.D>.56 or i>=2 and S.e<bb and S.D>.76)
 def al(S):
  for b in ae(aH(S.K)):
   S.C=b
   if b:S.an()
   yield from S.i(y,S.n[:2],u,af(S.n[2],am*(S.H+S.ag)),S.G,R=31,Z=lambda i,d,e:i>=1 and S.a is not M and S.d is not M)
   if S.a is M or S.d is M:S.b=aJ;return
   if not(yield from S.P(S.ad,S.ah,S.at,4)):return
aV=G[32].split();az={24:G[97],25:G[98],28:G[98],38:G[99]};bi=dict(zip(G[100],ba(h[:-1])))
def unpack(raw):return c(bD(raw))
def aZ(k,p,e=M):
 d={};q=ak(k);x=aG(k)
 if k in az:q.append(az[k])
 n=[];f=M
 for i,(h,a,b,z)in E(q):
  W=e(z)if e else M;j=W.tobytes()if e else M
  if j not in d:c=aY(p,W,G[47])if e else p;d[j]=c,bh(k,c.tobytes())
  c,v=d[j];r,s=v[i]if i<aH(v)else(0,0);g=a+r,b+s;l=aB(v)and h<25
  if l and h in(4,14)and 90<z<94:
   if f is M:f=aF(M,2);f.j(bS(c,G[94],interpolation=bw))
   m,w=f.e(h==14,U([a,b])*ax,z=ax*z-.88);o=m*am+([.32,0]if h==14 else[.54,.08]+m*2.2)
   if w>(.53 if h==14 else.56)and J.linalg.norm(o-[a,b])<9:g=o
  t=bg((*g,z),h,x,c,l);t.b,t.z,t.o=aV[h],z,W;t.s=l;t.r=aB(g[0]==a and g[1]==b);n.append(t)
 return n,all(u for _,u in d.values())
def bz(e):
 f=' '.join(re.findall(bR,e.lower()));c=[]
 for a in re.split(G[33],f):
  b=g(a)
  if'bowl'in a:b.append(i)
  d=D if re.search(G[34],a)and F not in a else F;c.extend((o,d)for o in b)
 return c
def Policy(language,x,bank):
 def b(e,f=M):return aZ(bC(language,x),e,f)
 if x[2]<.91:
  a=bz(language)
  if a and(x[2]<.47 or aH(a)>1 and all(g==F for _,g in a)):return j(a,x,bank,b)
  k=bC(language,x);d=ak(k);c=[bi[h]for h,*_ in d[:-1]]if aV[d[-1][0]]==F else[]
  if c:return j([(n,F)for n in c],x,bank,b)
 return p(x,b)