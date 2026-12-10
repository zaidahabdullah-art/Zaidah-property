"""Bunyi 'smart' untuk motion graphic (tajuk) & animasi — kemas, korporat, bukan kartun.
python3 make_sfx_smart.py sfx   -> sfx/smart_swipe.wav, sfx/smart_glass.wav, sfx/smart_pulse.wav"""
import numpy as np, wave, sys
SR=48000; rng=np.random.default_rng(11)
def save(name,L,R=None):
    R=L if R is None else R
    m=max(np.abs(L).max(),np.abs(R).max()); L=L/m*0.8; R=R/m*0.8
    st=(np.stack([L,R],1)*32767).astype(np.int16)
    w=wave.open(name,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
def bp(x,lo,hi):   # band-pass melalui FFT
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x))
def sweep_noise(dur,f0,f1,bw=0.6):   # hingar ditapis dengan pusat frekuensi bergerak (whoosh)
    n=int(SR*dur); out=np.zeros(n); nz=rng.standard_normal(n); blk=1024
    fc=np.geomspace(f0,f1,n//blk+1)
    for i,s in enumerate(range(0,n,blk)):
        seg=nz[max(0,s-blk):s+2*blk]; y=bp(seg,fc[i]*(1-bw),fc[i]*(1+bw))
        o=s-max(0,s-blk); out[s:s+blk]=y[o:o+min(blk,n-s)]
    return out
def reverb(x,dur=0.45,mix=0.18):
    n=int(SR*dur); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR/(dur/5)); ir=bp(ir,300,9000)
    wet=np.convolve(x,ir)[:len(x)+n]; dry=np.concatenate([x,np.zeros(len(wet)-len(x))])
    return dry+wet/np.abs(wet).max()*np.abs(x).max()*mix
def env(n,a,d):
    t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-np.maximum(t-a,0)/d)
OUT=sys.argv[1] if len(sys.argv)>1 else 'sfx'
# A) SWIPE udara — selari dengan tajuk meluncur dari kanan: whoosh lembut + pan kanan->tengah + 'tap' rendah halus
n=int(SR*0.34); t=np.arange(n)/SR
wh=sweep_noise(0.34,900,4200,0.5)*np.sin(np.pi*np.clip(t/0.30,0,1))**1.5
tap=np.zeros(n); k=int(SR*0.26); tt=np.arange(n-k)/SR
tap[k:]=np.sin(2*np.pi*95*tt)*np.exp(-tt/0.05)*0.6 + bp(rng.standard_normal(n-k),2000,7000)*np.exp(-tt/0.004)*0.25
x=wh*0.7+tap; pan=np.clip(1-t/0.26,0,1)   # 1=kanan
x=reverb(x,0.35,0.15); pan=np.concatenate([pan,np.zeros(len(x)-n)])
save(f'{OUT}/smart_swipe.wav',x*np.sqrt(1-pan*0.6),x*np.sqrt(0.4+pan*0.6))
# B) GLASS TICK — ketukan kaca halus (gaya UI premium), sedikit gema
n=int(SR*0.5); t=np.arange(n)/SR
g=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/d) for f,a,d in [(1318,1,0.09),(2637,0.45,0.05),(3951,0.18,0.03),(659,0.25,0.12)])
g*=np.minimum(t/0.0015,1)
pre=np.zeros(n); m=int(SR*0.07); pre[:m]=sweep_noise(0.07,3000,8000,0.4)*np.linspace(0,1,m)**2*0.12
x=np.concatenate([pre[:m],g])[:n+m]
save(f'{OUT}/smart_glass.wav',reverb(x,0.5,0.22))
# C) PULSE dalam — whoosh pendek ke 'boom-klik' rendah ala sinematik/korporat
n=int(SR*0.6); t=np.arange(n)/SR
wh=np.zeros(n); m=int(SR*0.16); wh[:m]=sweep_noise(0.16,600,2500,0.5)*np.linspace(0,1,m)**2
k=m; tt=np.arange(n-k)/SR; f=70+90*np.exp(-tt/0.03)
boom=np.zeros(n); boom[k:]=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/0.12)
clk=np.zeros(n); clk[k:]=bp(rng.standard_normal(n-k),1500,6000)*np.exp(-tt/0.003)
x=wh*0.35+boom*0.8+clk*0.3
save(f'{OUT}/smart_pulse.wav',reverb(x,0.5,0.12))
print('ok')
