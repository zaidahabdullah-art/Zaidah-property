import numpy as np, wave, sys
SR=48000
rng=np.random.default_rng(7)
def save(name,x):
    x=np.clip(x,-1,1); x=(x*32767).astype(np.int16)
    st=np.stack([x,x],1)
    w=wave.open(name,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
def lp(x,a):  # one-pole lowpass
    y=np.zeros_like(x); s=0.0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
# --- shutter: mechanical click-clack (two filtered noise bursts + metallic ring)
def burst(dur,decay,a):
    n=int(SR*dur); t=np.arange(n)/SR
    nz=rng.standard_normal(n)
    hp=nz-lp(nz,a)
    return hp*np.exp(-t/decay)
sh=np.zeros(int(SR*0.35))
b1=burst(0.06,0.008,0.15); sh[:len(b1)]+=b1*0.9
t=np.arange(int(SR*0.05))/SR; ring=np.sin(2*np.pi*3200*t)*np.exp(-t/0.01)*0.25; sh[:len(ring)]+=ring
o=int(SR*0.085); b2=burst(0.08,0.012,0.25); sh[o:o+len(b2)]+=b2*0.75
ring2=np.sin(2*np.pi*2400*t)*np.exp(-t/0.012)*0.2; sh[o:o+len(ring2)]+=ring2
sh=sh/np.abs(sh).max()*0.8
save(sys.argv[1]+'/shutter.wav',sh)
# --- title: soft airy whoosh rising into a gentle sparkle
n=int(SR*0.9); t=np.arange(n)/SR
nz=rng.standard_normal(n)
env=np.sin(np.pi*np.clip(t/0.75,0,1))**2
# swept bandpass via varying lowpass coefficient
y=np.zeros(n); s1=s2=0.0
for i in range(n):
    a=0.02+0.25*(t[i]/0.9)
    s1+=a*(nz[i]-s1); s2+=a*(s1-s2); y[i]=s1-s2*0.6
wh=y*env
wh/=np.abs(wh).max()
sp=np.zeros(n)
for f,d in [(1760,0.42),(2637,0.48),(3520,0.54)]:
    k=int(SR*d); tt=np.arange(n-k)/SR
    sp[k:]+=np.sin(2*np.pi*f*tt)*np.exp(-tt/0.12)*0.18
ti=wh*0.6+sp
ti/=np.abs(ti).max(); ti*=0.7
save(sys.argv[1]+'/title.wav',ti)
print('ok')

# --- click: klik ringkas & tajam (macam klik tetikus / UI "click") — pilihan pengguna untuk video rumah Bukit Beruang
n=int(SR*0.12); t=np.arange(n)/SR
nz=rng.standard_normal(n); hpn=nz-lp(nz,0.35)
ck=hpn*np.exp(-t/0.0025)*0.9
ck+=np.sin(2*np.pi*4200*t)*np.exp(-t/0.004)*0.5
ck+=np.sin(2*np.pi*1900*t)*np.exp(-t/0.006)*0.45
ck+=np.sin(2*np.pi*190*t)*np.exp(-t/0.012)*0.35
o=int(SR*0.018); ck[o:]+= (hpn[:n-o]*np.exp(-t[:n-o]/0.0018)*0.35)   # 'tik' kedua kecil (release)
ck=ck/np.abs(ck).max()*0.85
save(sys.argv[1]+'/click.wav',ck)
print('click ok')
