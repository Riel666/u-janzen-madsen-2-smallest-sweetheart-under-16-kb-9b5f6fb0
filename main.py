import json,os
D={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'friend','bored':'game'}
def W(s):
 o=[];a=''
 for c in s:
  if c.isalnum():a+=c
  elif a:o.append(a);a=''
 if a:o.append(a)
 return o
f=[x for x in os.listdir('/input') if x.endswith('.in')][0]
d=json.load(open('/input/'+f))
m=d['message'];mw=set(x.lower() for x in W(m) if len(x)>2)
n=[]
for h in d['history']:
 if h.startswith('user: '):
  t=h[6:]
  if set(x.lower() for x in W(t))&mw:n+=[x for x in W(t) if x[0].isupper() and x!='I']
w=D[d['mood']]
r=d['name']+', '+w+'!'+(' '+' '.join(n) if n else '')+' '+w+' again'
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[x for x in dict.fromkeys([y for y in W(m) if y[0].isupper() and y!='I'])][:10]})+'\n')
