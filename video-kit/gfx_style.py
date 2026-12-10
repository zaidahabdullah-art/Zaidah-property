"""Gaya 'Aiman v2' — tiru video contoh (BULANAN / RM1000).
Tajuk: 2 baris, atas putih Montserrat ExtraBold, bawah kuning serif (Abhaya Libre).
Caption: 1 perkataan, Archivo Expanded Black putih, rapat -6%, muncul lembut, bawah dagu.
Transisi overlay: kilat (masuk = hitam->api->putih->magenta->putih; keluar = bokeh emas->putih)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, functools, math
W,H=1080,1920; SS=2
import os
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')+'/'
CF=FD+'archivo-expanded-900.ttf'  # caption: Archivo Expanded Black (font no. 2 pilihan pengguna)
YEL=(242,196,0)
TITLE_TOP=355; CAP_CY=1035

def _shadow(im,blur,k):
    a=im.split()[3].filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(min(255,v*k)))
    s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(a); return Image.alpha_composite(s,im)


def _tracked(d,cx,base,text,font,track,fill,stroke=0):
    """draw text centred at cx with letter-spacing `track` (px, negative = rapat). Kerning kept via prefix lengths."""
    n=len(text); total=font.getlength(text)+track*(n-1)
    x0=cx-total/2
    for i,ch in enumerate(text):
        x=x0+font.getlength(text[:i])+track*i
        d.text((x,base),ch,font=font,fill=fill,anchor='ls',stroke_width=stroke,stroke_fill=fill)
    return total

def _tw(font,text,track): return font.getlength(text)+track*(len(text)-1)

# Tajuk: font, saiz & kerapatan boleh ditetapkan. Lalai (sejak video Bukit Beruang) = SAMA font dengan caption
# (Archivo Expanded Black, rapat -6%). Gaya lama: T1F=Montserrat-Black 112/-4%, T2F=libre-caslon-700 176/-5%.
T1F=CF; T2F=CF
T1_SIZE=84; T2_SIZE=124; T1_TRACK=-0.06; T2_TRACK=-0.06; T1_STROKE=0; T2_STROKE=0
T1_MAXW=920; T2_MAXW=960
@functools.lru_cache(None)
def title_sprites(l1,l2):
    """returns (sprite_line1, sprite_line2, y_offset_line2) — tebal & rapat."""
    s1=T1_SIZE; s2=T2_SIZE
    f1=ImageFont.truetype(T1F,s1*SS); tr1=T1_TRACK*s1*SS
    while _tw(f1,l1,tr1)>T1_MAXW*SS and s1>40: s1-=2; f1=ImageFont.truetype(T1F,s1*SS); tr1=T1_TRACK*s1*SS
    f2=ImageFont.truetype(T2F,s2*SS); tr2=T2_TRACK*s2*SS
    while _tw(f2,l2,tr2)>T2_MAXW*SS and s2>50: s2-=2; f2=ImageFont.truetype(T2F,s2*SS); tr2=T2_TRACK*s2*SS
    def one(text,f,tr,fill,stroke):
        b=f.getbbox(text,anchor='ls'); pad=40*SS
        cw=W*SS; ch=int(b[3]-b[1])+2*pad
        im=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(im)
        _tracked(d,cw/2,pad-b[1],text,f,tr,fill,stroke)
        pass  # tiada shadow (pengguna mahu belakang tulisan clear)
        return im.resize((cw//SS,ch//SS),Image.LANCZOS), (pad-b[1])/SS, (-b[1])/SS
    i1,base1,cap1=one(l1,f1,tr1,(255,255,255,255),int(T1_STROKE*SS))
    i2,base2,cap2=one(l2,f2,tr2,YEL+(255,),int(T2_STROKE*SS))
    # baris 2 rapat: jarak antara bawah baris 1 dan atas huruf baris 2 = 6% saiz baris 1
    gap=0.06*s1
    y2 = base1 + gap + cap2 - base2      # top of sprite2 relative to top of sprite1
    return i1,i2,y2

def ease_out(x): x=min(max(x,0),1); return 1-(1-x)**4
def _hblur(im,px):
    """horizontal motion blur by averaging shifted copies."""
    px=int(abs(px))
    if px<2: return im
    a=np.asarray(im).astype(np.float32); n=min(12,px); acc=np.zeros_like(a)
    for k in range(n):
        sh=int(round(-px/2+px*k/(n-1)))
        acc+=np.roll(a,sh,axis=1)
    return Image.fromarray((acc/n).astype(np.uint8),'RGBA')

def _place(c,spr,x,y,alpha,blur):
    if alpha<=0.004: return
    im=_hblur(spr,blur)
    if alpha<0.999:
        im=im.copy(); im.putalpha(im.split()[3].point(lambda v:int(v*alpha)))
    c.alpha_composite(im,(round(x),round(y)))

IN_DUR=0.38; OUT_DUR=0.22; SLIDE=140; LINE2_DELAY=0.07
# ---- GAYA TAJUK (pengguna pilih gabungan no. 2 + no. 4, sejak Dis 2026) ----
#  no. 4 "GARIS AKSEN" (lalai):  baris1 putih kecil dengan garis kuning kiri-kanan, baris2 kuning BESAR.
#  no. 2 "KICKER + HARGA BESAR": tulis l2 sebagai 'BESAR|kecil' -> l1 = kicker kecil jarang (Montserrat),
#        BESAR = kuning sangat besar, kecil = perkataan jarang di bawah (cth 'RM1,000|SEBULAN'). Untuk harga/gaji.
#  TITLE_STYLE='classic' -> gaya lama 2 baris (title_sprites di atas).
TITLE_STYLE='mix'
MONB=FD+'Montserrat-Black.ttf'
TB=440   # garis dasar baris pertama (px, bingkai 1080x1920)
def _line_sprite(text,font,size,track,fill,maxw=960,accent=False):
    """satu baris penuh-lebar; pulangkan (sprite, baseline_y_dalam_sprite, saiz_akhir)."""
    while True:
        f=ImageFont.truetype(font,size*SS); tr=track*size*SS
        if _tw(f,text,tr)<=maxw*SS*(0.80 if accent else 1) or size<=30: break
        size-=2
    b=f.getbbox(text,anchor='ls'); pad=40*SS
    cw=W*SS; ch=int(b[3]-b[1])+2*pad; base=pad-b[1]
    im=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(im)
    tw=_tracked(d,cw/2,base,text,f,tr,fill)
    if accent:   # garis kuning kiri & kanan, separas tengah huruf
        ym=base-0.36*size*SS; L=90*SS; g=30*SS
        for sgn in (-1,1):
            x0=cw/2+sgn*(tw/2+g); d.line([(x0,ym),(x0+sgn*L,ym)],fill=YEL+(255,),width=6*SS)
    return im.resize((cw//SS,ch//SS),Image.LANCZOS), base/SS, size

@functools.lru_cache(None)
def title_layout(l1,l2):
    """senarai (sprite, y_atas, delay)."""
    WH=(255,255,255,255); Y=YEL+(255,)
    if '|' in l2:   # gaya no. 2
        big,small=l2.split('|',1)
        k,kb,_=_line_sprite(l1,MONB,40,0.12,WH,maxw=1000)
        g,gb,gs=_line_sprite(big,CF,150,-0.06,Y,maxw=980)
        m,mb,_=_line_sprite(small,MONB,40,0.35,WH,maxw=1000)
        b0=TB-20; b1=b0+0.93*gs; b2=b1+60
        return [(k,b0-kb,0.0),(g,b1-gb,0.07),(m,b2-mb,0.14)]
    # gaya no. 4
    a,ab,as_=_line_sprite(l1,CF,70,-0.04,WH,maxw=960,accent=True)
    g,gb,gs=_line_sprite(l2,CF,150,-0.06,Y,maxw=980)
    b0=TB; b1=b0+0.90*gs
    return [(a,b0-ab,0.0),(g,b1-gb,LINE2_DELAY)]

def draw_title(c,t,t0,t1,l1,l2,first=False,last=False):
    """Masuk: meluncur dari kanan + motion blur + fade, berhenti licin (tiada lantunan).
       Keluar: pudar + kabur + sedikit ke kiri."""
    if not (t0<=t<t1+OUT_DUR): return
    if TITLE_STYLE=='classic':
        s1,s2,y2=title_sprites(l1,l2); lines=[(s1,TITLE_TOP-40,0.0),(s2,TITLE_TOP-40+y2,LINE2_DELAY)]
    else: lines=title_layout(l1,l2)
    for spr,yy,dl in lines:
        lt=t-t0-dl
        if lt<0: continue
        p=ease_out(lt/IN_DUR)
        dx=(1-p)*SLIDE
        vel=SLIDE*4*(1-min(lt/IN_DUR,1))**3/IN_DUR/30   # px per frame
        al=min(1,lt/(IN_DUR*0.5))
        blur=vel*1.6
        if not last and t>=t1-0.0001:
            q=min(1,(t-t1)/OUT_DUR); qe=q*q
            dx=-60*qe; al*= (1-q); blur=40*q
        _place(c,spr,dx,yy,al,blur)

CAP_SIZE=50     # Archivo Expanded Black
CAP_TRACK=-0.06 # jarak huruf -6% saiz font (pilihan "C" pengguna)
CAP_MAXW=760    # zon selamat TikTok: caption tak masuk lajur butang kanan (x>940)
@functools.lru_cache(None)
def cap_sprite(word):
    s=CAP_SIZE
    while True:
        f=ImageFont.truetype(CF,s*SS); tr=CAP_TRACK*s*SS
        if _tw(f,word,tr)<=CAP_MAXW*SS or s<=30: break
        s-=2
    bb=f.getbbox(word,anchor='ls'); tw=_tw(f,word,tr); pad=24*SS
    cw=int(tw)+2*pad; ch=int(bb[3]-bb[1])+2*pad
    im=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(im)
    _tracked(d,cw/2,pad-bb[1],word,f,tr,(255,255,255,255),stroke=CAP_BOLD*SS)
    pass  # tiada shadow
    return im.resize((cw//SS,ch//SS),Image.LANCZOS)

CAP_IN=0.14
CAP_BOLD=0   # Archivo Black dah cukup tebal; tiada stroke
def draw_caption(c,t,t0,word):
    """Muncul lembut: pudar masuk + zoom kecil 0.88->1.0, ease-out, TIADA lantunan."""
    spr=cap_sprite(word)
    x=min(max((t-t0)/CAP_IN,0),1); e=1-(1-x)**3
    sc=0.88+0.12*e; al=e
    im=spr if abs(sc-1)<1e-3 else spr.resize((max(1,round(spr.size[0]*sc)),max(1,round(spr.size[1]*sc))),Image.BICUBIC)
    if al<0.999:
        im=im.copy(); im.putalpha(im.split()[3].point(lambda v:int(v*al)))
    c.alpha_composite(im,(round(W/2-im.size[0]/2),round(CAP_CY-im.size[1]/2+(1-e)*6)))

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
