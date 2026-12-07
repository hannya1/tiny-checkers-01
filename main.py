import json,os,sys,urllib.error as V,urllib.request as U
R=range
I=enumerate
J=int.bit_count
X=[(i%4*2+i//4%2,i//4)for i in R(32)]
N=[chr(97+x)+str(y+1)for x,y in X]
T=[[X.index((x+a,y+b))if(x+a,y+b)in X else -1 for a,b in((-1,1),(1,1),(-1,-1),(1,-1))]for x,y in X]
M=[1<<i for i in R(32)]
F=[lambda u:(u&235802126)<<3|(u&0xf0f0f0f0)<<4,lambda u:(u&252645135)<<4|(u&0x70707070)<<5,lambda u:(u&235802126)>>5|(u&0xf0f0f0f0)>>4,lambda u:(u&252645135)>>4|(u&0x70707070)>>3]
P=[[100+abs(y-s)*5+2*(min(x,7-x)+min(y,7-y))+25*(abs(y-s)==6)for x,y in X]for s in(0,7)]
C=[275+3*(min(x,7-x)+min(y,7-y))for x,y in X]
E=[[[sum(w[j*8+i]for i in R(8)if t>>i&1)for t in R(256)]for j in R(4)]for w in P+[C]+[[P[c][i]+5*(i//4 if c==0 else 7-i//4)for i in R(32)]for c in(0,1)]]
B=16000
def j(b,s,i,k,h,c):
 f0=0;o=b[0]|b[1]|b[2]|b[3];e=b[2-s]|b[3-s]
 for d in(R(4)if k else R(s,s+2)):
  v=T[i][d];t=T[v][d]if v>=0 else -1
  if t>=0 and e&M[v] and not o&M[t]:
   f0=1;a=list(b);a[s+k]^=M[i];a[2-s]&=~M[v];a[3-s]&=~M[v];z=not k and t//4==7*(s==0);a[s+(k or z)]|=M[t];a=tuple(a)
   if z:c.append((h+(t,),a,len(h)))
   else:j(a,s,t,k,h+(t,),c)
 if not f0 and len(h)>1:c.append((h,b,len(h)-1))
def g(b,s,Q=0):
 c=[];q=[];u=b[s]|b[s+1];e=b[2-s]|b[3-s];o=~(u|e)&0xffffffff
 L=[(d,F[d](b[s+1]|(b[s]if d&2==s else 0)))for d in(R(4)if b[s+1]else R(s,s+2))]
 if any(F[d](t&e)&o for d,t in L):
  while u:
   v=u&-u;u-=v;i=v.bit_length()-1;j(b,s,i,b[s+1]&v>0,(i,),c)
  return len(c)if Q==1 else c
 if Q:
  n=sum(J(t&o)for d,t in L)
  if Q==1:return n
  q=[(0,0,-n)]*(n>0)
  if not b[s]&(15<<24-10*s):return q
 for d,t in L:
  u=t&o
  if Q:u&=F[d](b[s])&(15<<28-14*s)
  while u:
   v=u&-u;u-=v;t=v.bit_length()-1;i=T[t][d^3];k=b[s+1]&M[i]>0;a=list(b);a[s+k]^=M[i];a[s+(k or t//4==7*(s==0))]|=v;q.append(((i,t),tuple(a),0))
 return q
def v(b,s,m):
 z=0;l=J(b[0]|b[1]|b[2]|b[3])<=8
 for c in(0,2):
  w=sum(E[c//2+3*l][j][b[c]>>8*j&255]+E[2][j][b[c+1]>>8*j&255]for j in R(4))
  w+=12*(b[2-c]>0)*J(b[c]&(15<<14*c))+35*(l and J(b[2-c])==1 and not b[3-c])*J(b[c+1])
  z+=w if c==s else -w
 return z+3*(m-g(b,2-s,1))+8
def cr(b,s,r):return b[s]&M[r[0]] and r[-1]//4==7*(s==0)
def f(b,s,d,a,z,p):
 global n
 if n>=A:raise RuntimeError
 n+=1;d*=d>0;o=a;k=b,s;e=H.get(k);h=e and e[3]
 if e and e[0]>=d:
  _,w,t,_=e
  if not t or(w>=z if t>0 else w<=a):return w
 m=g(b,s,2*(not d))
 if not m:return -30000+p
 w=-40000
 if m[0][2]<0:
  w=v(b,s,-m.pop(0)[2])
  if not m or w>=z:H[k]=0,w,w>=z,h;return w
  if w>a:a=w
 m=[((r==h)*2**60+(t and t+J(b[3-s]^c[3-s]))*2**40+(r in K[p])*2**32+Y.get((s,r[0],r[-1]),0),-i,r,c,t)for i,(r,c,t)in I(m)];m.sort(reverse=True)
 for i,(_,_,r,c,t)in I(m):
  D=d-1+(d>0 and J(b[s])!=J(c[s]))
  x=-f(c,2-s,D,-z,-a,p+1)if i==0 else -f(c,2-s,D,-a-1,-a,p+1)
  if i and a<x<z:x=-f(c,2-s,D,-z,-a,p+1)
  if x>w:w,h=x,r
  if x>a:a=x
  if a>=z:
   if not t:
    K[p]=[r]+[q for q in K[p]if q!=r][:1];u=(s,r[0],r[-1]);Y[u]=Y.get(u,0)+(d or 1)**2
   break
 H[k]=(d,w,(w>=z)-(w<=o),h)
 return w
def parse(p):return tuple(sum(M[i]for i,x in I(p[:32])if x==c)for c in'bBwW')
def c(p,_=None):
 global n,H,K,Y,A
 b=parse(p);s=2*(p.split()[1]=='w');m=g(b,s);h=m[0][0];n=0;H={};K=[()]*256;Y={};A=5000 if not m[0][2]and abs(v(b,s,len(m)))<=20 and J(b[0]|b[1])==J(b[2]|b[3])and not(b[0]&15<<24|b[2]&240)else B
 if m[1:]:
  for d in R(1,65):
   try:w=f(b,s,d,-40000,40000,0)
   except RuntimeError:break
   h=H[b,s][3]
   if abs(w)>29000:break
 return ''.join(N[i]for i in h)
def post(p,b):
 r=U.Request(os.environ['MAKEFUN_ENV_URL']+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with U.urlopen(r)as f:return json.load(f)
 except V.HTTPError as e:sys.exit(f'{p}: HTTP {e.code} {e.read().decode(errors="replace")}')
if __name__=='__main__':
 while True:
  G=post('/game',{})
  if G['status']=='done':break
  while G['status']=='your_move':G=post('/move',{'game':G['game'],'move':c(G['position'],G['legal_moves'])})
  print(f"game {G['game']}: {G['outcome']} by {G['reason']}",file=sys.stderr)
 print(f"done: {G.get('wins')} won, {G.get('draws')} drawn, {G.get('losses')} lost",file=sys.stderr)
