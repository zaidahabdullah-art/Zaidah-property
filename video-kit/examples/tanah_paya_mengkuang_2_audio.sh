# Reduce noise KUAT (angin + bunyi pecah) — video Paya Mengkuang 2. N = jumlah sampel orig_audio.wav
K=video-kit/models/sh.rnnn
# strong: 2x highpass 110Hz (angin), adeclick (pecah/klik), RNNoise penuh, afftdn; jumlah lewat = 1679 sampel
ffmpeg -i orig_audio.wav -af "highpass=f=110,highpass=f=110,adeclick,arnndn=m=$K:mix=1.0" den.wav
ffmpeg -i den.wav -af "afftdn=nr=12:nf=-40:tn=1,lowpass=f=11000,atrim=start_sample=1679,asetpts=N/SR/TB,apad=whole_len=$N" strong.wav
# gentle (0-5.6s, suara tenggelam dalam angin; RNNoise penuh memadamkannya): highpass 250x2, RNNoise mix 0.6, afftdn nr20; lewat 1680
ffmpeg -i orig_audio.wav -af "highpass=f=250,highpass=f=250,arnndn=m=$K:mix=0.6,afftdn=nr=20:nf=-35,lowpass=f=11000,atrim=start_sample=1680,asetpts=N/SR/TB,apad=whole_len=$N" gentle.wav
# main_audio = gentle untuk t<5.6, crossfade 0.3s ke strong (python). Sahkan lag 0 berbanding orig yang di-highpass.
