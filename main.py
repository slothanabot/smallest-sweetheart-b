import json, os
T="happy yay sad hug tired rest anxious breathe angry vent excited woohoo lonely beside bored game".split()
def S(t):
 o=[];a=''
 for x in t:
  if x.isalnum():a+=x
  elif a:o.append(a);a=''
 if a:o.append(a)
 return o
N=lambda w:w!='I' and w[:1].isupper()
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(x for x in os.listdir(I) if x.endswith('.in'))[0]
c=json.load(open(os.path.join(I,f),encoding='utf-8'))

m=S(c['message']);g={w.lower() for w in m if len(w)>2}
r=[]
for h in c['history']:
 if h[:6]=='user: ':
  b=S(h[6:])
  if any(len(w)>2 and w.lower() in g for w in b):r+=[w for w in b if N(w) and w not in r]
n=[]
for w in m:
 if N(w) and w not in n:n.append(w)
p='Hey %s, %s!'%(c['name'],T[T.index(c['mood'])+1])
if r:p+=' I recall %s.'%', '.join(r)
p+=(' Do tell me more about %s.'%m[0] if m else ' Do tell me more.')
os.makedirs(O,exist_ok=True)
open(os.path.join(O,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':p,'remember':['noted '+x for x in n[:10]]},ensure_ascii=False)+'\n')
