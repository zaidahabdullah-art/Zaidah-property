import sys,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
W,H,FPS,SS=1080,1920,30,2
FD='/home/user/Zaidah-property/video-kit/fonts/'
FB=FD+'plus-jakarta-sans-800.ttf'; FM=FD+'plus-jakarta-sans-500.ttf'; FS=FD+'plus-jakarta-sans-700.ttf'
ACC=tuple(int(x) for x in sys.argv[3].split(',')) if len(sys.argv)>3 else (132,104,255)
WH=(255,255,255); SH=(25,12,60)
X0=70; TOPY=int(__import__("os").environ.get("TOPY","375")); HS=96; SUBS=40; LH=float(__import__("os").environ.get("LH","0.86"))
def ease_back(x,k=1.25):
    x=min(max(x,0),1); x-=1; return 1+x*x*((k+1)*x+k)
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def word_img(w,font,size,col):
    f=ImageFont.truetype(font,size*SS); b=f.getbbox(w,anchor='ls'); pad=30*SS
    im=Image.new('RGBA',(int(b[2]-b[0])+2*pad,int(b[3]-b[1])+2*pad),(0,0,0,0))
    ImageDraw.Draw(im).text((pad-b[0],pad-b[1]),w,font=f,fill=col+(255,),anchor='ls')
    im=im.resize((im.size[0]//SS,im.size[1]//SS),Image.LANCZOS)
    # bayang lembut (seperti contoh): warna gelap-ungu, kabur, sedikit ke bawah
    a=im.split()[3].filter(ImageFilter.GaussianBlur(12)).point(lambda v:int(min(255,v*0.75)))
    sh=Image.new('RGBA',im.size,SH+(0,)); sh.putalpha(a)
    out=Image.new('RGBA',im.size); out.alpha_composite(sh,(0,5)); out.alpha_composite(im)
    return out,(pad-b[1])/SS,(pad-b[0])/SS,f.getlength(w)/SS,f.getlength(' ')/SS
def layout(tokens,font,size,y0,lh,maxw=860):
    out=[]; x=X0; y=y0
    for w,acc in tokens:
        im,bl,lx,adv,sp=word_img(w,font,size,ACC if acc else WH)
        if x+adv>X0+maxw and x>X0: x=X0; y+=lh
        out.append((im,x-lx,y-bl)); x+=adv+sp*0.9
    return out,y
def pill(num):
    f=ImageFont.truetype(FS,30*SS); tw=f.getlength(num)/SS
    w,h=int(tw+64),50; im=Image.new('RGBA',((w+40)*SS,(h+40)*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([20*SS,24*SS,(20+w)*SS,(24+h)*SS],h*SS//2,fill=(0,0,0,60))
    im=im.filter(ImageFilter.GaussianBlur(8*SS)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([20*SS,20*SS,(20+w)*SS,(20+h)*SS],h*SS//2,fill=(255,255,255,245))
    d.ellipse([(20+18)*SS,(20+h/2-5)*SS,(20+28)*SS,(20+h/2+5)*SS],fill=ACC+(255,))
    d.text(((20+36)*SS,(20+h/2)*SS),num,font=f,fill=ACC+(255,),anchor='lm')
    return im.resize((im.size[0]//SS,im.size[1]//SS),Image.LANCZOS)
def anim_put(c,im,x,y,lt,dur=0.32,dy=36,blur=10):
    if lt<=0: return
    p=min(lt/dur,1); e=ease_back(p,1.2); a=ease(p*1.4)
    img=im
    b=blur*(1-ease(p))
    if b>0.5: img=img.filter(ImageFilter.GaussianBlur(b))
    if a<1: img=img.copy(); img.putalpha(img.split()[3].point(lambda v:int(v*a)))
    c.alpha_composite(img,(int(x),int(y+dy*(1-e))))
class Card:
    def __init__(s,num,head,sub,t0,t1):
        s.num=num; s.t0=t0; s.t1=t1; s.pill=pill(num)
        s.head,yl=layout(head,FB,HS,TOPY+150,HS*LH)
        s.sub,_=layout([(w,False) for w in sub.split()],FM,SUBS,yl+80,SUBS*1.35)
    def draw(s,c,t):
        if not(s.t0<=t<s.t1+0.3): return
        lt=t-s.t0; L=Image.new('RGBA',(W,H))
        anim_put(L,s.pill,X0-20,TOPY,lt,0.3,20,6)
        for i,(im,x,y) in enumerate(s.head): anim_put(L,im,x,y,lt-0.15-i*0.16)
        st=0.15+len(s.head)*0.16+0.15
        for i,(im,x,y) in enumerate(s.sub): anim_put(L,im,x,y,lt-st-i*0.09,0.28,14,6)
        if t>s.t1:   # keluar: pudar + kabur
            q=min((t-s.t1)/0.3,1); L=L.filter(ImageFilter.GaussianBlur(q*14)); L.putalpha(L.split()[3].point(lambda v:int(v*(1-q))))
        c.alpha_composite(L)
CARDS=[Card('01',[('Rumah',True),('Teres',True),('Setingkat',False),('Intermediate',False)],'Taman Bunga Raya, Bukit Beruang, Melaka.',0.2,4.2),
       Card('02',[('30',True),('x',True),('65',True),('Keluasan',False),('Rumah',False)],'Ruang luas untuk keluarga besar.',4.6,8.4),
       Card('03',[('RM2,600',True),('Gaji',False),('Dah',False),('Layak',False)],'Pembeli rumah pertama, boleh PM Aiman.',8.8,12.6)]
N=int(13*FPS)
rd=subprocess.Popen(['ffmpeg','-v','error','-ss',sys.argv[1],'-i',sys.argv[2],'-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE)
out=sys.argv[4] if len(sys.argv)>4 else 'soft.mp4'
wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-vf',__import__('os').environ.get('VF','scale=720:1280,format=yuv420p'),'-c:v','libx264','-crf','19','-preset','fast',out],stdin=subprocess.PIPE)
for i in range(N):
    c=Image.frombytes('RGBA',(W,H),rd.stdout.read(W*H*4))
    for cd in CARDS: cd.draw(c,i/FPS)
    wr.stdin.write(c.tobytes())
wr.stdin.close(); wr.wait(); print('ok')
