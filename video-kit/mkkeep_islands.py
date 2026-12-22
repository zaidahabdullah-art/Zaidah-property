import numpy as np,json,math,sys
r=np.load('work/rms.npy'); t=json.load(open('work/tr.json'))
EXCL=json.loads(sys.argv[1]); END=float(sys.argv[2])
N=len(r); wm=np.zeros(N,bool)
for s in t:
    for w in s['words']:
        a=max(0,int((w['s']-0.25)*100)); b=min(N,int((w['e']+0.25)*100)); wm[a:b]=True
import os; act=(r>float(os.environ.get("TH","-32")))&wm
for a,b in EXCL: act[int(a*100):int(b*100)]=False
act[int(END*100):]=False
# islands
isl=[];i=0
while i<N:
    if act[i]:
        j=i
        while j<N and act[j]: j+=1
        isl.append([i,j]); i=j
    else: i+=1
# merge gaps < 0.30s
m=[]
for a,b in isl:
    if m and a-m[-1][1]<30: m[-1][1]=b
    else: m.append([a,b])
m=[x for x in m if x[1]-x[0]>=8]   # buang letupan < 80ms
keep=[]
for a,b in m:
    s=a/100-0.08; e=b/100+0.12
    for ea,eb in EXCL:   # jangan masuk ke julat dikecualikan
        if s<eb<=a/100: s=max(s,eb)
        if b/100<=ea<e: e=min(e,ea)
    keep.append([int(math.floor(s*30)),int(math.ceil(e*30))])
k2=[]
for k in keep:
    if k2 and k[0]<=k2[-1][1]: k2[-1][1]=max(k2[-1][1],k[1])
    else: k2.append(k)
json.dump(k2,open('work/keep.json','w'))
print(len(k2),'segs; dur',round(sum(b-a for a,b in k2)/30,2))
for a,b in k2: print(f'{a/30:.2f}-{b/30:.2f}',end='  ')
