import json,os,re,sys
W=re.compile(r'[^\W_]+').findall
N=lambda t:[w for w in W(t)if w[0].isupper()and w!='I']
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
a=sys.argv
if len(a)>1:
 i=a[1]
 o=a[2]if len(a)>2 else os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+os.path.basename(i).rsplit('.',1)[0]+'.out'
else:
 d=os.environ.get('MAKEFUN_INPUT_DIR','/input')
 f=sorted(x for x in os.listdir(d)if x.endswith('.in'))[0]
 i=d+'/'+f
 o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-3]+'.out'
d=json.load(open(i))
s={w.lower()for w in W(d['message'])if len(w)>2}
r=[]
for h in d['history']:
 if h[:6]=='user: ':
  t=h[6:]
  if any(len(w)>2 and w.lower()in s for w in W(t)):
   for n in N(t):
    if n not in r:r.append(n)
q=[]
for n in N(d['message']):
 if n not in q:q.append(n)
p=M[d['mood']]+', '+d['name']+'! '+(' '.join(r)+' 'if r else '')+"i'm right here with you."
os.makedirs(os.path.dirname(o)or'.',exist_ok=True)
open(o,'w').write(json.dumps({'reply':p,'remember':q[:10]})+'\n')
