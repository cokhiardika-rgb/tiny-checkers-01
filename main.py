import json,os,sys,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL")
def P(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception:sys.exit(p)
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate([(1,-1),(1,1),(-1,-1),(-1,1)]):
  h=r+a;g=f+b
  if 0<=h<8 and 0<=g<8:S[q][d]=h*4+(g>>1)
  h=r+2*a;g=f+2*b
  if 0<=h<8 and 0<=g<8:J[q][d]=h*4+(g>>1)
A=[0,0,2,4,7,11,16,0];M=[0]*32;K=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f%7==0:m-=1
 if r==0:m+=8 if f in (2,6) else 4 if f==4 else 0
 M[q]=m;K[q]=3*(min(f,7-f)+min(r,7-r))-6
def W(p,s,t):
 return p&3==1 and(t>=28 if s==0 else t<4)
def Z(p,s):
 return range(4) if p&3==2 else range(2) if s==0 else range(2,4)
def G(b,s):
 c=[]
 for q in range(32):
  p=b[q]
  if p and p>>2==s:D(b,q,p,0,[],c,s)
 if c:return c,1
 m=[]
 for q in range(32):
  p=b[q]
  if not p or p>>2!=s:continue
  k=p&3==2
  for d in Z(p,s):
   t=S[q][d]
   if t>=0 and not b[t]:m.append((q,t,0,W(p,s,t)))
 return m,0
def D(b,q,p,c,h,o,s):
 a=0;y=h+[q]
 for d in Z(p,s):
  t=J[q][d]
  if t<0 or b[t]:continue
  m=S[q][d];w=b[m]
  if not w or w>>2==s:continue
  a=1;b[m]=0;b[q]=0;b[t]=p
  if W(p,s,t):o.append((y[0],t,c|1<<m,1))
  else:D(b,t,p,c|1<<m,y,o,s)
  b[t]=0;b[m]=w;b[q]=p
 if not a and c:o.append((y[0],q,c,0))
def E(b,s):
 a=0;p=0;n=0
 for q,v in enumerate(b):
  if not v:continue
  n+=1;w=100 if v&3==1 else 130;x=M[q] if v==1 else M[31-q] if v==5 else K[q]
  if v>>2==0:a+=w;p+=w+x
  else:a-=w;p-=w+x
 t=a*(24-n);t=t//96 if t>=0 else -((-t)//96);t=a+p+t
 return t if s==0 else -t
N=[0,0];T={};H=[0]*2048;L=[None]*256
def R(b,s,d,a,y,l,q):
 N[0]+=1
 if N[0]>10000:N[1]=1;return 0
 if N[1] or q>=40:return 0
 m,c=G(b,s)
 if not m:return -100000+l
 if d<=0 and not c:return E(b,s)
 k=(bytes(b),s,q);z=T.get(k);t=None
 if z:
  t=z[3]
  if z[0]>=d:
   if z[1]==0:return z[2]
   if z[1]==1 and z[2]>=y:return z[2]
   if z[1]==2 and z[2]<=a:return z[2]
 o=[]
 for v in m:
  f,w,ca,cr=v;g=0
  if t is not None and v==t:g=1000000
  elif ca:
   x=0;h=ca
   while h:
    lb=h&-h;h-=lb;x+=130 if b[lb.bit_length()-1]&3==2 else 100
   g=500000+x*10+(100 if cr else 0)
  elif L[l]==v:g=300000
  else:g=H[s*1024+f*32+w]
  o.append((-g,v))
 o.sort();m=[v for _,v in o]
 B=-100001;w=m[0];o0=a
 for i,v in enumerate(m):
  f,t,ca,cr=v;p=b[f];h=[]
  x=ca
  while x:
   lb=x&-x;z=lb.bit_length()-1;h.append((z,b[z]));b[z]=0;x-=lb
  b[f]=0;b[t]=p+1 if cr else p
  z=-R(b,s^1,d-1,-y,-a,l+1,0 if ca else q+1) if i==0 else -R(b,s^1,d-1,-a-1,-a,l+1,0 if ca else q+1)
  if i and a<z<y:z=-R(b,s^1,d-1,-y,-a,l+1,0 if ca else q+1)
  b[t]=0;b[f]=p
  for z_,v_ in h:b[z_]=v_
  if N[1]:return 0
  if z>B:B=z;w=v
  if z>a:a=z
  if a>=y:
   if not ca and not cr:L[l]=v;H[s*1024+f*32+t]+=d*d+1
   break
 T[k]=(d,2 if B<=o0 else 1 if B>=y else 0,B,w)
 return B
def C(b,s,q,l):
 def P_(x):
  i=[]
  for j in range(0,len(x),2):i.append((int(x[j+1])-1)*4+((ord(x[j])-97)>>1))
  c=0
  for a_,b_ in zip(i,i[1:]):
   r=a_>>2;f=(a_&3)*2+(r&1);r2=b_>>2;f2=(b_&3)*2+(r2&1);c|=1<<(((r+r2)//2)*4+(((f+f2)//2)>>1))
  p=b[i[0]];return (i[0],i[-1],c,W(p,s,i[-1]))
 r=[P_(x) for x in l]
 if len(r)==1:return l[0]
 d=dict(zip(r,l));o={v:0 for v in r};B=r[0]
 for dp in range(1,9):
  N[0]=0;N[1]=0;a=-100001;u0=sorted(r,key=lambda v:-o[v]);c={};w=u0[0]
  for v in u0:
   f,t,ca,cr=v;p=b[f];h=[]
   x=ca
   while x:
    lb=x&-x;z=lb.bit_length()-1;h.append((z,b[z]));b[z]=0;x-=lb
   b[f]=0;b[t]=p+1 if cr else p
   z=-R(b,s^1,dp-1,-100001,-a,1,0 if ca else q+1)
   b[t]=0;b[f]=p
   for z_,v_ in h:b[z_]=v_
   if N[1]:break
   c[v]=z
   if z>a:a=z;w=v
  if N[1]:break
  o=c;B=w
 return d[B]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split();b=[0]*32
  for i,ch in enumerate(z[0]):
   if ch!=".":b[i]={"b":1,"B":2,"w":5,"W":6}[ch]
  g=P("/move",{"game":g["game"],"move":C(b,0 if z[1]=="b" else 1,int(z[2]),g["legal_moves"])})
