"""Gaya 'Aiman v2' — tiru video contoh (BULANAN / RM1000).
Tajuk: 2 baris, atas putih Montserrat ExtraBold, bawah kuning serif (Abhaya Libre).
Caption: 1 perkataan, Bebas Neue putih, bounce masuk, bawah dagu.
Transisi overlay: kilat (masuk = hitam->api->putih->magenta->putih; keluar = bokeh emas->putih)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, functools, math
W,H=1080,1920; SS=2
import os
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')+'/'
T1F=FD+'Montserrat-ExtraBold.ttf'; T2F=FD+'libre-caslon-text-400.ttf'; CF=FD+'bebas-neue-400.ttf'
YEL=(242,196,0)
TITLE_TOP=355; CAP_CY=1035

def _shadow(im,blur,k):
    a=im.split()[3].filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(min(255,v*k)))
    s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(a); return Image.alpha_composite(s,im)

@functools.lru_cache(None)
def title_sprite(l1,l2):
    s1=106; s2=172
    f2=ImageFont.truetype(T2F,s2*SS)
    while f2.getlength(l2)>940*SS and s2>110: s2-=6; f2=ImageFont.truetype(T2F,s2*SS)
    f1=ImageFont.truetype(T1F,s1*SS)
    while f1.getlength(l1)>900*SS and s1>60: s1-=4; f1=ImageFont.truetype(T1F,s1*SS)
    cw=W*SS; 
    b1=f1.getbbox(l1,anchor='ls'); b2=f2.getbbox(l2,anchor='ls')
    cap1=-b1[1]; cap2=-b2[1]
    pad=30*SS
    base1=pad+cap1
    base2=base1+int(s1*0.12*SS)+cap2       # baris kedua rapat bawah baris pertama
    ch=base2+max(b2[3],0)+pad
    im=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((cw//2,base1),l1,font=f1,fill=(255,255,255,255),anchor='ms')
    d.text((cw//2,base2),l2,font=f2,fill=YEL+(255,),anchor='ms',stroke_width=3*SS,stroke_fill=YEL+(255,))
    im=_shadow(im,6*SS,0.55)
    return im.resize((cw//SS,ch//SS),Image.LANCZOS)

def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def draw_title(c,t,t0,t1,l1,l2,first=False,last=False):
    if not (t0<=t<t1): return
    spr=title_sprite(l1,l2)
    IN=0.25 if not first else 0.0001; OUT=0.15
    p=ease((t-t0)/IN); q=min(max((t-(t1-OUT))/OUT,0),1) if not last else 0
    al=p*(1-q); sc=0.92+0.08*p
    if al<=0.003: return
    im=spr
    if abs(sc-1)>1e-3: im=spr.resize((round(spr.size[0]*sc),round(spr.size[1]*sc)),Image.BICUBIC)
    if al<0.999:
        im=im.copy(); im.putalpha(im.split()[3].point(lambda v:int(v*al)))
    c.alpha_composite(im,(round(W/2-im.size[0]/2),round(TITLE_TOP-30*sc)))

@functools.lru_cache(None)
def cap_sprite(word):
    s=74; f=ImageFont.truetype(CF,s*SS)
    bb=f.getbbox(word,anchor='ms'); pad=24*SS
    cw=int(bb[2]-bb[0])+2*pad; ch=int(bb[3]-bb[1])+2*pad
    im=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((cw//2,pad-bb[1]),word,font=f,fill=(255,255,255,255),anchor='ms')
    im=_shadow(im,4*SS,0.7)
    return im.resize((cw//SS,ch//SS),Image.LANCZOS)

def bounce(x):
    # 0..1 over ~0.22s: 0.6 -> 1.12 -> 0.97 -> 1.0
    if x>=1: return 1.0
    return 1+ (0.6-1)*math.exp(-6*x)*math.cos(x*math.pi*2.2)
def draw_caption(c,t,t0,word):
    spr=cap_sprite(word)
    x=(t-t0)/0.28
    sc=bounce(x)
    im=spr if abs(sc-1)<1e-3 else spr.resize((max(1,round(spr.size[0]*sc)),max(1,round(spr.size[1]*sc))),Image.BICUBIC)
    c.alpha_composite(im,(round(W/2-im.size[0]/2),round(CAP_CY-im.size[1]/2)))

# ---------------- kilat / flash ----------------
LW,LH=135,240
yy,xx=np.mgrid[0:LH,0:LW].astype(np.float32); xx/=LW; yy/=LH
def _img(rgb,a):
    rgba=np.dstack([np.clip(rgb,0,255),np.clip(a,0,1)*255]).astype(np.uint8)
    return Image.fromarray(rgba,'RGBA').resize((W,H),Image.BILINEAR)
def _blob(cx,cy,r): return np.exp(-(((xx-cx)/r)**2+((yy-cy)*(LH/LW)*0.56/r)**2))
def _full(col,a): return _img(np.ones((LH,LW,3))*np.array(col,np.float32),np.ones((LH,LW))*a)
def _bokeh(seed,a,white=0.0):
    rng=np.random.default_rng(seed)
    m=np.zeros((LH,LW))
    for _ in range(9):
        m+= _blob(rng.uniform(0,1),rng.uniform(0,1),rng.uniform(0.12,0.35))*rng.uniform(0.5,1)
    m=np.clip(m/ m.max(),0,1)
    gold=np.array([255,180,40]); wh=np.array([255,250,235])
    t=np.clip(m+white,0,1)[...,None]
    rgb=gold*(1-t)+wh*t
    return _img(rgb,(0.35+0.65*m)*a)
def flash_in(k,seed=0):
    """k = frame index relative to first overlay frame (k=-1 last frame of old shot)."""
    if k==-1: return _full((0,0,0),1.0)
    if k==0:
        g=np.clip((xx*0.6+ (1-yy)*0.9)-0.35,0,1)          # diagonal kuning->hitam
        rgb=np.array([255,230,0])*g[...,None]
        return _img(rgb,np.ones_like(g))
    if k==1:
        m=np.clip(_blob(0.3,0.35,0.6)+_blob(0.8,0.2,0.4),0,1)
        rgb=np.array([230,40,10])*(1-m[...,None])+np.array([255,235,40])*m[...,None]
        return _img(rgb,0.88*np.ones_like(m))
    if k==2: return _img(np.ones((LH,LW,3))*np.array([255,252,215]),0.88+0.1*_blob(0.6,0.5,0.6))
    if k==3: return _full((255,255,250),0.96)
    if k==4:
        tt=yy[...,None]
        rgb=np.array([235,30,120])*(1-tt)+np.array([255,170,20])*tt
        return _img(rgb,0.5*np.ones_like(yy))
    if k==5: return _full((255,225,60),0.45)
    if k==6: return _full((255,253,240),0.93)
    if k==7: return _full((255,215,80),0.35)
    if k==8: return _full((255,220,120),0.15)
    return None
FLASH_IN_RANGE=(-1,8)
def flash_out(k,seed=0):
    """k relative to first frame of talking shot after overlay (k=0)."""
    if k==-6: return _bokeh(seed+1,0.75)
    if k==-5: return _bokeh(seed+2,0.95,white=0.5)
    if k==-4: return _full((255,252,240),0.9)
    if k==-3: return _bokeh(seed+3,0.8,white=0.2)
    if k==-2: return _full((255,240,200),0.18)
    if k==-1: return _full((255,255,255),0.97)
    if k==0:  return _full((255,255,255),0.25)
    return None
FLASH_OUT_RANGE=(-6,0)
