import os
import json,subprocess,re
KIT=os.path.dirname(os.path.abspath(__file__))
S=os.environ.get('WORK','work')  # folder kerja: main.mov, b*.mp4, main_audio.wav, tr.json, keep.json
FPS=30; PAD=0.12; MIN=0.40
BASE=[(0.0,31.6),(44.85,130.5),(143.2,174.96)]
out=subprocess.run(['ffmpeg','-hide_banner','-i',S+'/main_audio.wav','-af','silencedetect=noise=-32dB:d=0.4','-f','null','-'],capture_output=True,text=True).stderr
v=[float(x) for x in re.findall(r'silence_(?:start|end): ([0-9.]+)',out)]
sil=list(zip(v[0::2],v[1::2]))
d=json.load(open(S+'/tr.json'))
ws=[(w['s'],w['e']) for s in d for w in s['words'] if w['e']-w['s']>0.03]
ws+=[(44.96,45.36),(45.36,45.82)]; ws.sort()
gaps=[(a[1],b[0]) for a,b in zip(ws,ws[1:]) if b[0]-a[1]>=MIN]
def sub(iv,words):
    res=[iv]
    for a,b in words:
        nr=[]
        for x,y in res:
            if b<=x or a>=y: nr.append((x,y)); continue
            if a>x: nr.append((x,a))
            if b<y: nr.append((b,y))
        res=nr
    return res
real=[w for w in ws if w[1]-w[0]<0.8]
sil2=[]
for iv in sil: sil2+= [r for r in sub(iv,real) if r[1]-r[0]>=MIN]
cand=sorted(sil2+gaps+[(47.03,48.03),(89.83,94.72)])
# merge overlapping
m=[]
for a,b in cand:
    if m and a<=m[-1][1]: m[-1]=(m[-1][0],max(m[-1][1],b))
    else: m.append((a,b))
cuts=[(a+PAD,b-PAD) for a,b in m if b-a-2*PAD>=0.2]
# build keep = BASE minus cuts
keep=[]
for a,b in BASE:
    cur=a
    for c0,c1 in cuts:
        if c1<=cur or c0>=b: continue
        if c0>cur: keep.append((cur,c0))
        cur=max(cur,c1)
    if cur<b: keep.append((cur,b))
keep=[(round(a*FPS),round(b*FPS)) for a,b in keep]
keep=[(a,b) for a,b in keep if b-a>=8]
json.dump(keep,open(S+'/keep.json','w'))
tot=sum(b-a for a,b in keep)/FPS
print('cuts:',' '.join(f'{a:.2f}-{b:.2f}' for a,b in cuts))
print('segments',len(keep),'duration',round(tot,2))
