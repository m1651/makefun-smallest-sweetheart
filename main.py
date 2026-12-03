import json,os,re,sys
W=re.compile(r'[^\W_]+')
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
def w(s):return W.findall(s)
def n(s):return[x for x in w(s) if x[0].isupper() and x!='I']
try:f=sorted(x for x in os.listdir('/input') if x.endswith('.in'))
except OSError:f=[]
if f:
 i=f[0];d=json.load(open('/input/'+i,encoding='utf-8'));os.makedirs('/output',exist_ok=True);o=open('/output/'+i[:-3]+'.out','w',encoding='utf-8')
else:
 d=json.load(sys.stdin);o=sys.stdout
m=d['message'];v={x.lower() for x in w(m) if len(x)>2}
r=[]
for h in d['history']:
 if h[:6]=='user: ' and any(len(x)>2 and x.lower() in v for x in w(h[6:])):r+=n(h[6:])
r=list(dict.fromkeys(r))
e=[]
for x in n(m):
 if x not in e:e.append(x)
if len(e)>10:
 t=[];c=''
 for x in e:
  if c and len(c)+1+len(x)>100:t.append(c);c=x
  else:c=c+' '+x if c else x
 if c:t.append(c)
 e=t
s=f"{d['name']}, {M[d['mood']]}! "+('thinking of '+' and '.join(r)+', always here for you.' if r else 'thinking of you, always here for you.')
if len(s)>400:s=f"{d['name']}, {M[d['mood']]}! thinking of "+' '.join(r)+'.'
if len(s)>400:s=f"{d['name']}, {M[d['mood']]}! "+' '.join(r)+'.'
c=[h[11:] for h in d['history'] if h[:11]=='companion: ']
if c and ' '.join(w(s)).lower()==' '.join(w(c[-1])).lower():s=s+' again' if len(s)<395 else s.replace('thinking of ','',1)
o.write(json.dumps({'reply':s,'remember':e},ensure_ascii=False)+'\n')
