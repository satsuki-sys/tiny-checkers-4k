import os,json,urllib.request as u
S=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i in range(32):
 r,k=i//4,i%4;f=2*k+(r&1)
 for a in(-1,1):
  for c in(-1,1):
   n,m=r+a,f+c
   if 0<=n<8 and 0<=m<8:
    S[i].append(n*4+(m-(n&1))//2)
    x,y=r+2*a,f+2*c
    if 0<=x<8 and 0<=y<8:J[i].append((n*4+(m-(n&1))//2,x*4+(y-(x&1))//2))
def jp(b,i,fo,pa,ou):
 p=b[i];w=1 if p=='b' else-1 if p=='w' else 0;g=0
 for j,l in J[i]:
  if b[j] in fo and b[l]=='.' and(not w or l//4-i//4==2*w):
   g=1;q=b[j];b[j]='.';b[l]=p;b[i]='.'
   cr=(p=='b' and l//4==7)or(p=='w' and l//4==0)
   if cr:b[l]=p.upper()
   if cr:ou.append(pa+[l])
   else:jp(b,l,fo,pa+[l],ou)
   b[i]=p;b[j]=q;b[l]='.'
 if not g and len(pa)>1:ou.append(pa)
def gen(b,s):
 fo='wW' if s=='b' else 'bB';me='bB' if s=='b' else 'wW';cp=[];qu=[]
 for i,p in enumerate(b):
  if p not in me:continue
  o=[];jp(b,i,fo,[i],o);cp+=o
  if not o:
   w=1 if p=='b' else-1 if p=='w' else 0
   for t in S[i]:
    if b[t]=='.' and(not w or t//4-i//4==w):qu.append([i,t])
 return cp or qu
def do(b,m):
 c=[];p=b[m[0]];b[m[0]]='.'
 for x,y in zip(m,m[1:]):
  if abs(y//4-x//4)==2:
   rx=x//4;fx=2*(x%4)+(rx&1);ry=y//4;fy=2*(y%4)+(ry&1);rm=(rx+ry)//2
   q=rm*4+((fx+fy)//2-(rm&1))//2;c.append((q,b[q]));b[q]='.'
 b[m[-1]]=p.upper() if(p=='b' and m[-1]//4==7)or(p=='w' and m[-1]//4==0)else p
 return c
def un(b,m,c,p):
 b[m[-1]]='.';b[m[0]]=p
 for i,v in c:b[i]=v
def ev(b):
 t=0;n=0
 for i,p in enumerate(b):
  if p=='.':continue
  n+=1;r=i//4;f=2*(i%4)+(r&1);ce=3 if 2<=f<=5 else 0
  if p=='b':v=100+4*r+ce+(5 if r==0 else 0)
  elif p=='w':v=-100-4*(7-r)-ce-(5 if r==7 else 0)
  elif p=='B':v=175+ce
  else:v=-175-ce
  t+=v
 return t+t*(24-n)//48
TT={};ND=0;LIM=20000
class A(Exception):pass
def key(m):return(0,-len(m)) if abs(m[1]//4-m[0]//4)==2 else(1,-(1 if m[-1]//4 in(0,7)else 0))
def qs(b,s,a,be):
 global ND;ND+=1
 if ND>LIM:raise A
 ms=gen(b,s)
 if not ms:return-99999
 if abs(ms[0][1]//4-ms[0][0]//4)!=2:return ev(b) if s=='b' else-ev(b)
 bs=-10**9;o='w' if s=='b' else'b';ms.sort(key=key)
 for m in ms:
  p=b[m[0]];c=do(b,m);v=-qs(b,o,-be,-a);un(b,m,c,p)
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:break
 return bs
def sr(b,s,d,a,be):
 global ND;ND+=1
 if ND>LIM:raise A
 if d<=0:return qs(b,s,a,be)
 ms=gen(b,s)
 if not ms:return-99999
 if len(TT)>200000:TT.clear()
 k=''.join(b)+s+str(d)
 if k in TT:return TT[k]
 bs=-10**9;o='w' if s=='b' else'b';ms.sort(key=key)
 for m in ms:
  p=b[m[0]];c=do(b,m);v=-sr(b,o,d-1,-be,-a);un(b,m,c,p)
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:break
 TT[k]=bs
 return bs
def root(b,s,ms):
 global ND;ND=0
 bm=ms[0];o='w' if s=='b' else'b';ms.sort(key=key)
 for d in range(1,15):
  try:
   a=-10**9;db=-10**9;dm=ms[0]
   for m in ms:
    p=b[m[0]];c=do(b,m);v=-sr(b,o,d-1,-10**9,-a);un(b,m,c,p)
    if v>db:db=v;dm=m
    if v>a:a=v
   bm=dm;ms.remove(dm);ms.insert(0,dm)
  except A:break
 return bm
def post(p,d):
 q=u.Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
 return json.load(u.urlopen(q))
def nm(i):
 r=i//4;return chr(97+2*(i%4)+(r&1))+str(r+1)
U=os.environ['MAKEFUN_ENV_URL']
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 if g.get('status')!='your_move':continue
 z=g['position'].split();b=list(z[0]);s=z[1]
 ms=gen(b,s)
 m=ms[0] if len(ms)==1 else root(b,s,ms)
 mv=''.join(nm(i) for i in m);lm=g.get('legal_moves') or[]
 if mv not in lm:mv=lm[0]
 post('/move',{'game':g['game'],'move':mv})
