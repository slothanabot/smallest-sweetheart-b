import json, os
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
K=set('yay wonderful delighted celebrate glad sunshine sorry hug comfort gentle tissues heart rest nap cozy recharge cheer pillow breathe steady safe calm slowly grounded vent unfair fuming rant frustrating steam thrilling buzzing woohoo eager ecstatic hype company together friend beside alone visit game puzzle adventure explore riddle quest as an ai language model chatbot assistant stupid idiot dumb pathetic loser shut up whatever go away who cares not my problem'.split())
def W(s):
 o=[];c=''
 for ch in s:
  if ch.isalnum():c+=ch
  elif c:o.append(c);c=''
 if c:o.append(c)
 return o
def N(w):return w!='I' and w[0].isupper()

def main():
 a=os.environ.get('MAKEFUN_INPUT_DIR','/input');b=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 f=[x for x in os.listdir(a) if x.endswith('.in')][0]
 d=json.load(open(os.path.join(a,f),encoding='utf-8'))
 g=W(d['message']);L={w.lower() for w in g if len(w)>=3};r=[]
 for h in d['history']:
  if h.startswith('user: '):
   l=W(h[6:])
   if any(len(w)>=3 and w.lower() in L for w in l):
    for w in l:
     if N(w) and w not in r:r.append(w)
 v='today'
 for w in g:
  if len(w)>=3 and w.lower() not in K:v=w;break
 p=d['name']+', '+M[d['mood']]+'!'
 if r:p+=' Holding '+' and '.join(r)+' close,'
 p+=' '+v+' sounds like a lot right now.'
 n=[]
 for w in g:
  if N(w) and w not in n:n.append(w)
 e=[];c='noted'
 for x in n:
  if len(c)+1+len(x)>100:e.append(c);c='noted '+x
  else:c+=' '+x
 if n:e.append(c)
 open(os.path.join(b,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':p,'remember':e[:10]},ensure_ascii=False)+'\n')
main()
