import json,glob,re,os
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[x for x in W(s)if x!='I'and x[0].isupper()]
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
g=glob.glob(i+'/*.in')[0]
c=json.load(open(g))
m={x.lower()for x in W(c['message'])if len(x)>2}
u=[h[6:]for h in c['history']if h[0]=='u']
v=[h[11:]for h in c['history']if h[0]=='c']
r=[]
for l in u:
 if any(2<len(x)and x.lower()in m for x in W(l)):r+=N(l)
M='happy yay sad sorry tired rest anxious breathe angry vent excited woohoo lonely company bored game'.split()
t='Oh '+c['name']+', '+M[M.index(c['mood'])+1]+'!'
if r:t+=' I remember '+', '.join(r)+'.'
while v and[x.lower()for x in W(t)]==[x.lower()for x in W(v[-1])]:t+=' again'
json.dump({'reply':t,'remember':N(c['message'])},open(o+'/'+g[len(i)+1:-3]+'.out','w'))
