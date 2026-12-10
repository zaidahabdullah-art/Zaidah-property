"""Jalur ticker bergerak (gaya video contoh 'The Cutting Guide ... link in bio')."""
import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS,SS=1080,1920,30,2
FD='/home/user/Zaidah-property/video-kit/fonts/'
FBI=FD+'source-serif-4-700-italic.ttf'; FI=FD+'source-serif-4-400-italic.ttf'
PILL=tuple(int(x) for x in os.environ.get('PILL','255,204,0').split(','))
PILLTXT=tuple(int(x) for x in os.environ.get('PILLTXT','20,20,20').split(','))
BAND_Y=int(os.environ.get('BAND_Y',285)); BH=78; FS=36; SPEED=float(os.environ.get('SPEED',150))
BOLD='Bercadang menjual rumah atau tanah?'
REST='Saya sedia membantu dari proses penilaian sehingga urusan jualan ·'
PTXT=os.environ.get('PTXT','PM Aiman')
def segment():
    fb=ImageFont.truetype(FBI,FS*SS); fi=ImageFont.truetype(FI,FS*SS); fp=ImageFont.truetype(FBI,(FS-4)*SS)
    h=BH*SS; parts=[]; x=0
    wb=fb.getlength(BOLD); wr=fi.getlength(' '+REST); wp=fp.getlength(PTXT)+44*SS
    total=int(60*SS+wb+wr+20*SS+wp+120*SS)
    im=Image.new('RGBA',(total,h),(0,0,0,0)); d=ImageDraw.Draw(im); cy=h//2
    # ikon rumah (garis putih)
    s=18*SS; x0=10*SS
    d.line([(x0,cy-2),(x0+s,cy-s-2),(x0+2*s,cy-2)],fill='white',width=3*SS,joint='curve')
    d.rectangle([x0+5*SS,cy-4,x0+2*s-5*SS,cy+s-6],outline='white',width=3*SS)
    d.rectangle([x0+s-4*SS,cy+6*SS,x0+s+4*SS,cy+s-6],fill='white')
    x=60*SS; base=cy+FS*SS*0.36
    d.text((x,base),BOLD,font=fb,fill='white',anchor='ls'); x+=wb
    d.text((x,base),' '+REST,font=fi,fill=(235,235,235),anchor='ls'); x+=wr+20*SS
    ph=(FS+6)*SS; d.rounded_rectangle([x,cy-ph/2,x+wp,cy+ph/2],ph/2,fill=PILL)
    d.text((x+22*SS,base-2*SS),PTXT,font=fp,fill=PILLTXT,anchor='ls'); x+=wp
    d.ellipse([x+52*SS,cy-5*SS,x+62*SS,cy+5*SS],fill='white')
    return im.resize((total//SS,h//SS),Image.LANCZOS)
SEG=segment(); SW=SEG.size[0]
STRIP=Image.new('RGBA',(SW*(W//SW+3),BH),(0,0,0,0))
for k in range(W//SW+3): STRIP.alpha_composite(SEG,(k*SW,0))
def band(t):
    L=Image.new('RGBA',(W,BH),(0,0,0,int(255*0.42)))
    off=int((t*SPEED)%SW); L.alpha_composite(STRIP.crop((off,0,off+W,BH)))
    return L
if __name__=='__main__':
    ss,src,dur,out=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]
    N=int(dur*FPS)
    rd=subprocess.Popen(['ffmpeg','-v','error','-ss',ss,'-i',src,'-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE)
    wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','18','-preset','fast',out],stdin=subprocess.PIPE)
    for i in range(N):
        c=Image.frombytes('RGBA',(W,H),rd.stdout.read(W*H*4)); fi=min(1,i/(0.4*FPS))
        b=band(i/FPS)
        if fi<1: b.putalpha(b.split()[3].point(lambda v:int(v*fi)))
        c.alpha_composite(b,(0,BAND_Y-BH//2)); wr.stdin.write(c.tobytes())
    wr.stdin.close(); wr.wait(); print('ok',SW)
