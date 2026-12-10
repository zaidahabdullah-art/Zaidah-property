import sys, json, re, os, subprocess, wave, numpy as np
KIT=os.environ.get('KIT',os.path.dirname(os.path.abspath(__file__)))
S=os.environ.get('WORK','work')  # folder kerja: main.mov, b*.mp4, main_audio.wav, tr.json, keep.json
sys.path.insert(0,KIT)
from gfx_style import *
import gfx_style; gfx_style.CAP_CY=int(os.environ.get('CAP_CY',gfx_style.CAP_CY))
FPS=30
KEEP=[tuple(k) for k in json.load(open(S+'/keep.json'))]
NOUT=sum(b-a for a,b in KEEP); LIM=int(os.environ.get('LIM','0')) or NOUT
def src2out(t):
    f=t*FPS; acc=0
    for a,b in KEEP:
        if f<a: return acc/FPS
        if f<b: return (acc+f-a)/FPS
        acc+=b-a
    return acc/FPS
DUR=NOUT/FPS
# ---- words (same cleaning as v1) ----
d=json.load(open(S+'/tr.json'))
words=[]
for si,s in enumerate(d):
    for w in s['words']: words.append([w['w'].strip(),w['s'],w['e'],si])
words=[w for w in words if w[1]<86.5]   # buang halusinasi 'Terima kasih kerana menonton'
def in_keep(a,b): return any(a*FPS<kb and b*FPS>ka for ka,kb in KEEP)
words=[w for w in words if in_keep(w[1],w[2])]
mw=[]
for w in words:
    if mw and (w[0].startswith(',') or w[0].startswith('-')): mw[-1][0]+=w[0]; mw[-1][2]=w[2]
    else: mw.append(w)
FIX={'besi':'BERSIH','layakkan':'KELAYAKAN','eh':'','tized,':'TILED','tized':'TILED','layarkan':'KELAYAKAN','rm2,600':'RM2,600','rm2,600,':'RM2,600','rm2,700':'RM2,700','teras':'TERES','rm22':'22','rm22,':'22','rm70':'70','rm65':'65','x':'X','kapos':'CAR PORCH','alu':'ALOR',
     'besi':'BASIC','rm2300,':'RM2,300','rm2400,':'RM2,400','rm2500':'RM2,500','1000':'RM1,000','1100':'RM1,100'}
FIX['besi']='BERSIH'   # 'gaji besi' = gaji bersih
def norm(t):
    k=t.lower()
    if k in FIX: return FIX[k]
    return re.sub(r'[?.!,]+$','',t).upper()
mw=[[norm(w[0]),w[1],w[2],w[3]] for w in mw]
j=[]
for w in mw:
    if len(j)>=2 and j[-1][0]=='X' and j[-2][0].isdigit() and w[0].isdigit():
        j.pop(); j[-1]=[j[-1][0]+' X '+w[0],j[-1][1],w[2],j[-1][3]]
    else: j.append(w)
mw=j
caps=[]
for i,w in enumerate(mw):
    a=src2out(w[1]); e=src2out(w[2])+0.25
    if i+1<len(mw): e=min(max(e,src2out(mw[i+1][1])) if src2out(mw[i+1][1])-src2out(w[2])<0.6 else e, src2out(mw[i+1][1]))
    if e-a>=0.06 and w[0]: caps.append((a,e,w[0]))
# ---- titles: 2 baris, sentiasa ada, bertukar ikut topik (masa sumber) ----
# ---- Tajuk SOFT REVEAL kuning + TICKER promosi (gaya terkini) ----
import title_soft as TS, ticker as TK
def HTOK(acc,rest): return [(w,True) for w in acc.split()]+[(w,False) for w in rest.split()]
TT=[(0.0,'Taman Bunga Raya','Bukit Beruang','Melaka.'),
    (5.40,'Hot','Area','Duduk sendiri, sewa atau homestay.'),
    (14.06,'Rumah Teres','Setingkat','Intermediate lot.'),
    (17.04,'Car Porch','Luas','Ruang lepak, pagar boleh tolak.'),
    (31.56,'Fully Mosaic','Fully Tiled',''),
    (36.30,'3 Bilik','2 Bilik Air',''),
    (45.22,'Muat Katil','Queen','Boleh letak wardrobe dan perabot.'),
    (53.06,'Dapur','Sangat Luas','Panjang dan lebar.'),
    (64.16,'Table Top','Disediakan',''),
    (67.80,'Non-Bumi','Lot','Terbuka kepada semua bangsa.'),
    (72.02,'RM2,600','Gaji Bersih','Dah layak memiliki rumah ini.'),
    (78.16,'Rumah Pertama','Pembeli','Gaji RM2,600 hingga RM2,700 seorang.'),
    (81.78,'PM','Aiman','Aiman akan check kelayakan.')]
SHOW_CAPS=False   # pengguna: caption bawah dagu tak payah
CARDS=[]; TITLES=[]
for i,(t,acc,rest,sub) in enumerate(TT):
    t0=src2out(t); t1=src2out(TT[i+1][0]) if i+1<len(TT) else DUR+5
    CARDS.append(TS.Card(f"{i+1:02d}",HTOK(acc,rest),sub,t0+(0.12 if i else 0.3),t1))
    TITLES.append((t0,t1,acc,rest,i==0,i==len(TT)-1))
# Overlay masuk TEPAT pada perkataan (mula ~0.25s sebelum perkataan). Bersambung = potong terus.
OVL=[('b1.mp4',40.0,37.15,38.05),   # "...dan 2 BILIK AIR" -> tandas
     ('b1.mp4',6.0,38.05,41.45),    # "BILIK pertama dan bilik kedua ... luas" -> bilik
     ('b1.mp4',0.3,45.0,48.65),     # "untuk BILIK pertama ... katil queen" -> bilik
     ('b1.mp4',21.0,54.6,58.0),     # "ruangan DAPUR dia yang sangat luas" -> dapur
     ('b1.mp4',30.0,64.5,67.75)]    # "ada TABLETOP juga" -> tabletop
OVL=[(f,ci,round(src2out(a)*FPS),round(src2out(b)*FPS)) for f,ci,a,b in OVL]   # frame indices
json.dump({'caps':caps,'titles':TITLES,'ovl':OVL},open(S+'/plan2.json','w'),indent=1)
if len(sys.argv)>1: 
    for t in TITLES: print('T',round(t[0],2),round(t[1],2),t[2],'/',t[3])
    print(len(caps),'caption words; first:',caps[:8]); sys.exit()
# ---- kedudukan caption ikut dagu (chin.json dari chin_track.py), tetap sepanjang satu perkataan ----
CAP_MAX=1300   # shot badan penuh, ruang banyak bawah dagu
CHIN_GAP=40   # px antara dagu dan atas huruf caption
OUT2SRC=[f for a,b in KEEP for f in range(a,b)]
CHIN=json.load(open(S+'/chin.json')) if os.path.exists(S+'/chin.json') else None
CAP_DEFAULT=gfx_style.CAP_CY
# Caption TETAP satu kedudukan sepanjang video (pengguna tak mahu caption bergerak):
# bawah paras dagu paling rendah dalam bahagian yang disimpan.
CAP_FIXED=None
if CHIN is not None:
    _c=[CHIN[min(len(CHIN)-1,f)] for f in OUT2SRC]
    CAP_FIXED=int(min(CAP_MAX+60,max(960,max(_c)+CHIN_GAP+19)))
# Haar ada bacaan palsu (corak baju) -> max terlalu rendah. Disemak manual: dagu sebenar paling rendah ~y1150.
CAP_FIXED=int(os.environ.get('CAP_FIXED',1290))
print('caption y tetap =',CAP_FIXED)
def cap_y(t_out):
    if CAP_FIXED is not None: return CAP_FIXED
    if CHIN is None: return CAP_DEFAULT
    fo=min(len(OUT2SRC)-1,int(round(t_out*FPS))); fs=min(len(CHIN)-1,OUT2SRC[fo])
    return int(min(CAP_MAX,max(960,CHIN[fs]+CHIN_GAP+19)))   # 19 = separuh tinggi huruf Archivo 50px
# ---- audio ----
SR=48000; SPF=SR//FPS
def rw(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).astype(np.float32)/32768
src=rw(S+'/main_audio.wav'); parts=[]
for a,b in KEEP:
    seg=src[a*SPF:b*SPF].copy()
    if len(seg)<(b-a)*SPF: seg=np.vstack([seg,np.zeros(((b-a)*SPF-len(seg),2),np.float32)])
    f=int(0.012*SR); r=np.linspace(0,1,f)[:,None]; seg[:f]*=r; seg[-f:]*=r[::-1]; parts.append(seg)
aud=np.vstack(parts)
sh=rw(KIT+'/sfx/smart_glass.wav')   # bunyi 'smart' (glass tick) sesuai dengan soft reveal
def mix(x,t,g):
    i=int(t*SR); j=min(len(aud),i+len(x)); aud[i:j]+=x[:j-i]*g
# SEMUA bunyi = click: tajuk masuk, overlay masuk, overlay keluar
hits=[]
STARTS={o[2] for o in OVL}; ENDS={o[3] for o in OVL}
for f,ci,a,b in OVL:
    if a not in ENDS: hits.append(max(0,a/FPS-0.08))      # overlay masuk
    if b not in STARTS: hits.append(max(0,b/FPS-0.12))    # overlay keluar
for cd in CARDS:
    h=cd.t0+0.12
    if all(abs(h-x)>0.4 for x in hits): hits.append(h)   # tajuk masuk (elak bertindih)
hits.sort()
for h in hits: mix(sh,h,0.32)
print('shutter at',[round(h,2) for h in hits])
aud=np.clip(aud,-1,1)
w=wave.open(S+'/final_audio2.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((aud*32767).astype(np.int16).tobytes()); w.close()
# ---- video ----
sel='+'.join(f'between(n\\,{a}\\,{b-1})' for a,b in KEEP)
inputs=['-i',S+'/main.mov']; fg=f"[0:v]select='{sel}',setpts=N/{FPS}/TB[base0];"; last='base0'
for k,(f,ci,a,b) in enumerate(OVL):
    inputs+=['-i',S+'/'+f]
    fg+=f"[{k+1}:v]trim=start={ci}:duration={(b-a)/FPS+0.2},setpts=PTS-STARTPTS+{a/FPS}/TB[o{k}];"
    fg+=f"[{last}][o{k}]overlay=enable='between(t,{(a-0.5)/FPS:.4f},{(b-0.5)/FPS:.4f})':eof_action=pass[v{k}];"; last=f'v{k}'
n_in=len(OVL)+1
inputs+=['-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0']
fg+=f"[{n_in}:v]setpts=N/{FPS}/TB[gfx];[{last}][gfx]overlay=format=auto,format=yuv420p[vout]"
out=S+'/'+os.environ.get('OUT','master2.mov')
cmd=['ffmpeg','-v','error','-y',*inputs,'-i',S+'/final_audio2.wav','-filter_complex',fg,'-map','[vout]','-map',f'{n_in+1}:a',
     '-frames:v',str(LIM),'-t',str(LIM/FPS),'-c:v','libx264','-preset','medium','-crf','15','-c:a','pcm_s16le','-r',str(FPS),out]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
empty=Image.new('RGBA',(W,H),(0,0,0,0))
for fi in range(LIM):
    t=fi/FPS; c=empty.copy()
    for f,ci,a,b in OVL:
        fl=flash_in(fi-a, a) if a not in ENDS and FLASH_IN_RANGE[0]<=fi-a<=FLASH_IN_RANGE[1] else None
        if fl: c.alpha_composite(fl)
        fl=flash_out(fi-b, b) if b not in STARTS and FLASH_OUT_RANGE[0]<=fi-b<=FLASH_OUT_RANGE[1] else None
        if fl: c.alpha_composite(fl)
    tb=TK.band(t); fi_=min(1,t/0.4)
    if fi_<1: tb.putalpha(tb.split()[3].point(lambda v:int(v*fi_)))
    c.alpha_composite(tb,(0,TK.BAND_Y-TK.BH//2))
    for cd in CARDS: cd.draw(c,t)
    for a,e,wd in (caps if SHOW_CAPS else []):
        if a<=t<e:
            gfx_style.CAP_CY=cap_y(a); draw_caption(c,t,a,wd); break
    p.stdin.write(c.tobytes())
p.stdin.close(); p.wait(); print('DONE',p.returncode,flush=True)
