# End card iklan FB (2.4s) + sambung xfade 0.4s. Latar = bingkai akhir dikaburkan + digelapkan.
# ffmpeg: [m][e]xfade=transition=fade:duration=0.4:offset=<dur-0.4>, audio apad=pad_dur=2.0 (JANGAN afade — suara habis pada ~42.8s).
from PIL import Image,ImageDraw,ImageFilter,ImageFont
F='video-kit/fonts/'; W,H=1080,1920
bg=Image.open('last_src.png').convert('RGB').resize((W,H)).filter(ImageFilter.GaussianBlur(28))
bg=Image.blend(bg,Image.new('RGB',(W,H),(14,10,30)),0.62); d=ImageDraw.Draw(bg)
f=lambda w,s: ImageFont.truetype(F+f'plus-jakarta-sans-{w}.ttf',s); ACC=(255,204,0); X=90
def text(y,t,font,fill): d.text((X,y),t,font=font,fill=fill); return y+font.getbbox(t)[3]
pf=f(700,34); pt='RUMAH TERES 4 BILIK'; bw=pf.getlength(pt)+56
d.rounded_rectangle((X,560,X+bw,620),radius=30,fill=(255,255,255)); d.text((X+28,569),pt,font=pf,fill=(20,16,40))
text(660,'PM',f(800,150),ACC); text(800,'AIMAN',f(800,150),(255,255,255)); d.rectangle((X,980,X+120,988),fill=ACC)
y=text(1020,'Semak kelayakan anda hari ini.',f(700,46),(255,255,255))+22
y=text(y,'Freehold Bumi Lot · Dari RM1,200 sebulan',f(500,38),ACC)+18
text(y,'Taman Melaka Perdana, Alor Gajah, Melaka',f(500,38),(235,235,240)); bg.save('endcard.png')
