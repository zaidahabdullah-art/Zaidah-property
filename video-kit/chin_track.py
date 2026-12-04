"""Kesan kedudukan dagu sepanjang video utama (Haar face), simpan chin_y per frame sumber -> chin.json.
Guna: python3 chin_track.py work/main.mov work/chin.json"""
import cv2, numpy as np, json, sys
cap=cv2.VideoCapture(sys.argv[1]); n=int(cap.get(7))
fc=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
raw=np.full(n,np.nan); i=0; STEP=3
while True:
    ok,f=cap.read()
    if not ok: break
    if i%STEP==0:
        g=cv2.cvtColor(cv2.resize(f,(540,960)),cv2.COLOR_BGR2GRAY)
        fs=fc.detectMultiScale(g,1.08,5,minSize=(24,24))
        if len(fs):
            x,y,w,h=max(fs,key=lambda r:r[2]*r[3])
            raw[i]=2*(y+h)+2*0.12*h      # bawah kotak Haar + 12% tinggi muka ~ hujung dagu
    i+=1
idx=np.arange(n); ok=~np.isnan(raw)
v=raw.copy()
# buang outlier (jauh dari median)
med=np.nanmedian(v); v[np.abs(v-med)>250]=np.nan; ok=~np.isnan(v)
v=np.interp(idx,idx[ok],v[ok])
k=21; pad=np.pad(v,k//2,mode='edge'); v=np.array([np.median(pad[j:j+k]) for j in range(n)])
json.dump([round(float(x),1) for x in v],open(sys.argv[2],'w'))
print('frames',n,'detected',int(ok.sum()),'chin y p10/50/90',np.percentile(v,[10,50,90]).round())
