import csv,io,zipfile,sys,json,collections,math
y=sys.argv[1]; obj=collections.defaultdict(lambda:[0]*82); st=collections.defaultdict(lambda:[0,0,0])
with zipfile.ZipFile('pums-'+y+'.zip') as z:
 for name in z.namelist():
  if not name.endswith('.csv'):continue
  with z.open(name) as f:
   head=f.readline().decode().strip().split(','); pos={k.encode():i for i,k in enumerate(head)}
   si=pos.get(b'STATE',pos.get(b'ST')); ni=pos[b'NATIVITY']; mi=pos[b'MIG']; oi=pos[b'MIGSP']; wi=pos[b'PWGTP']; ri=[pos[('PWGTP'+str(i)).encode()] for i in range(1,81)]
   for ln in f:
    a=ln.rstrip().split(b','); state=a[si].decode().zfill(2)
    if int(state)>56:continue
    w=int(a[wi]); n=st[state]; n[1]+=w
    if a[ni]!=b'2':continue
    n[0]+=w
    if a[mi]!=b'2' or not a[oi]:continue
    n[2]+=w; b=obj[(a[oi].decode().zfill(3),state)]; b[0]+=1;b[1]+=w
    for j,i in enumerate(ri,2):b[j]+=int(a[i])
out=[]
for (o,s),(n,w,*reps) in obj.items():
 moe=round(1.645*math.sqrt(.05*sum((r-w)**2 for r in reps)))
 if n>=15 and moe<=.6*w:out.append([o,s,w,moe])
json.dump({'states':st,'routes':out},open('derived-'+y+'.json','w'),separators=(',',':'))
print(y,len(st),len(out),[sum(x[i] for x in st.values()) for i in range(3)],flush=True)
