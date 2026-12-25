# Zaidah Property — panduan edit video (WAJIB baca sebelum edit video)

Pengguna (ejen hartanah, penyampai "Aiman") hantar video mentah iPhone + B-roll (selalunya pautan Google Drive)
dan mahu reel menegak siap untuk dimuat turun. **Gaya rasmi = "Gaya Aiman v2"** di bawah. Ia ditiru dari video
contoh yang pengguna edit sendiri (tajuk "BULANAN / RM1000"). Jangan tukar gaya tanpa diminta.
Semua kod ada dalam `video-kit/`.

## Gaya Aiman v2 (ikut tepat)

**1. Tajuk atas kepala (motion graphic)**: ringkas, tak serabut.
- **GAYA PILIHAN TERKINI (Dis 2026) = "SOFT REVEAL" KUNING** — ditiru dari video contoh pengguna (`export_…mov`, tag "• 01"
  + "2 Dimensi Motion Graphics"). Kod rujukan: `video-kit/title_soft_demo.py` (belum disepadukan ke render.py).
  - Rata kiri (x=70), atas (pil y≈300). Pil putih kecil "• 01/02/03…" (titik & nombor warna aksen), nombor ikut topik.
  - Tajuk besar Plus Jakarta Sans 800, 96px; perkataan penting KUNING (255,204,0), lain PUTIH. Jarak baris RAPAT
    `LH=0.86` × saiz (pengguna minta rapat). Ayat kecil di bawah: Plus Jakarta Sans 500, 40px, putih.
  - Animasi: setiap perkataan naik dari bawah 36px + kabur→tajam + pudar masuk, 0.32s, ease-back kecil, sela 0.16s;
    ayat kecil perkataan demi perkataan (sela 0.09s). Keluar: kabur + pudar 0.3s.
  - Bayang lembut gelap-ungu (blur 12, 75%) di bawah tulisan supaya jelas atas latar cerah (gaya ini MEMANG ada bayang).
- Gaya-gaya di bawah (mix 2+4, classic) = sebelum ini, simpan sebagai pilihan.
- **GAYA TERKINI = gabungan no. 2 + no. 4** (pengguna pilih; `TITLE_STYLE='mix'` dalam gfx_style.py, `title_layout`):
  - no. 4 "garis aksen" (lalai): baris 1 putih Archivo 70px dengan garis kuning kiri-kanan, baris 2 kuning Archivo 150px.
  - no. 2 "kicker + harga besar": tulis `l2='RM1,000|SEBULAN'` → kicker kecil jarang (Montserrat Black 40px, +12%),
    harga kuning sangat besar, perkataan kecil jarang di bawah (+35%). Guna untuk harga / gaji / bulanan.
  - Butiran di bawah (Baris 1/Baris 2 ~84/124px) = gaya 'classic' sebelum ini (`TITLE_STYLE='classic'`).
- **Font SAMA dengan caption** (pengguna minta, sejak video Bukit Beruang): Archivo Expanded Black, rapat −6%, tanpa stroke.
- Baris 1: PUTIH, ~84px (`T1_SIZE`), huruf besar (cth `BUKIT BERUANG`).
- Baris 2: KUNING `#F2C400`, ~124px (`T2_SIZE`) (cth `MELAKA`). Saiz dikecilkan automatik kalau terlalu lebar.
- Jarak antara baris kecil (6% saiz baris 1). Semua tetapan di atas `title_sprites` dalam gfx_style.py.
  (Gaya lama: baris 1 Montserrat Black 112px −4%, baris 2 Libre Caslon Text Bold 176px −5% + stroke 2px.)
- Tengah, bahagian atas bingkai (atas kepala, top ≈ y 355 pada 1080×1920).
- **TIADA shadow / background / kotak** di belakang tulisan (tajuk & caption) — belakang mesti clear.
- Sentiasa ada di skrin. Bertukar ikut topik (harga, keluasan, car porch, bilik, dapur, lokasi, full loan, PM).
- **Animasi (ikut video contoh rakaman skrin "Ps Searching")**: MASUK = meluncur dari kanan (140px) dengan
  motion blur mendatar + pudar masuk, ease-out licin 0.38s, TIADA lantunan; baris 2 lewat 0.07s.
  KELUAR = pudar + kabur + sedikit ke kiri, 0.22s. Tajuk duduk DI ATAS transisi kilat.

**1b. Ticker promosi (pilihan, bila pengguna minta)**: `video-kit/ticker.py` — jalur gelap 42% lutsinar penuh lebar
(y≈300, tinggi 78px), teks bergerak kanan→kiri 150px/s, serif condong Source Serif 4 (tebal untuk soalan, biasa untuk ayat),
ikon rumah, pil kuning "PM Aiman". Ditiru dari video contoh pengguna ("The Cutting Guide … link in bio").
Ayat lalai: "Bercadang menjual rumah atau tanah? Saya sedia membantu dari proses penilaian sehingga urusan jualan".

**2. Caption bawah dagu** — ⚠️ Dis 2026: pengguna kata "caption bawah dagu tak payah" bagi video gaya baru
(ticker + soft reveal). Lalai sekarang = TIADA caption (`SHOW_CAPS=False`). Tanya dulu sebelum masukkan semula.
Butiran asal caption (kalau diminta semula):: SATU perkataan pada satu masa, ikut suara (word timestamps Whisper).
- Font **Archivo Expanded Black** (`fonts/archivo-expanded-900.ttf`, ≈ INTEGRAL-EB CapCut; pengguna pilih "no. 2"),
  putih, `CAP_SIZE=50`, **jarak huruf −6%** (`CAP_TRACK=-0.06`, pengguna pilih "C"), TANPA shadow, TANPA stroke
  (`CAP_BOLD=0`). Perkataan > 900px lebar dikecilkan automatik. (Dulu: Bebas Neue 74px + stroke 1px.)
- JANGAN render semula video lama bila pengguna cuma bincang font — tunggu arahan.
- Animasi setiap perkataan baru: **muncul lembut** (pudar + zoom kecil 0.88→1.0, ease-out 0.14s). Tak bergerak selepas tu.
  JANGAN guna bounce/lantunan — pengguna kata nampak kartun.
- Huruf besar. Betulkan ejaan: "teras"→TERES, "RM22 x RM65"→`22 X 65` (satu token), "kapos"→CAR PORCH,
  "Alu Gajah"→ALOR GAJAH, "besi"→BASIC, nombor harga → `RM1,000`.

**3. Overlay B-roll**: letak ikut apa yang disebut (car porch, ruang tamu, bilik, dapur, tandas).
JANGAN berterusan: overlay → kembali bercakap → overlay seterusnya. 3–4 saat setiap satu.
- Transisi MASUK (kilat): frame hitam → kuning/hitam pepenjuru → api oren-merah → putih kekuningan → putih →
  tint magenta-oren → tint kuning → putih → tint kuning pudar → jernih (`flash_in`, ~10 frame).
- Transisi KELUAR: bokeh emas → bokeh putih-emas → putih → bokeh emas → hangat → putih → shot bercakap (`flash_out`).

**4. Sound effect**: ⚠️ Dis 2026 (video Chinchin): pengguna TAK MAHU bunyi pada tajuk motion graphic — bunyi HANYA pada
overlay (masuk & keluar), `smart_glass.wav` gain 0.32. Lalai sekarang ikut ini.
Asal: SATU jenis sahaja — kini **click** (`sfx/click.wav`, pengguna minta sejak video Bukit Beruang;
dulu shutter kamera `sfx/shutter.wav`). Tanya/ikut permintaan pengguna. Dipakai pada:
- setiap kali tajuk atas kepala masuk (motion graphic),
- setiap kali overlay MASUK, dan setiap kali overlay KELUAR.
- Kalau dua bunyi jatuh dalam 0.4s, main satu sahaja (elak bertindih).
(`title_thock.wav` / `title.wav` — tidak dipakai lagi, disimpan sebagai pilihan.)

**5. Potong jeda janggal (awkward pauses)**: buang senyap > 0.4s (tinggal 0.12s setiap hujung),
buang perbualan belakang tabir (cakap dengan jurukamera, "okay… depan sikit") dan ulangan ayat.
Video & audio DIPOTONG PADA FRAME YANG SAMA (audio ikut sampel = frame × 1600 @48kHz/30fps) → mesti sync.
Pengguna sangat tegas: suara & video MESTI sama, tak boleh teregang. Sahkan tempoh video == audio.
**JANGAN POTONG PERCAKAPAN (pengguna tegas, Dis 2026)**: "jaga setiap yang saya cakap, bagi saya cakap sampai habis".
- Jangan buang ayat/frasa yang pengguna sebut kecuali jelas ulangan/salah sebut (cth JANGAN buang "siapa yang beli").
  Kalau ragu sama ada sesuatu frasa patut dibuang — TANYA dulu.
- Setiap titik potong: semak profil tenaga ±0.4s; hujung perkataan (bunyi 's', 'h' lembut) mesti habis —
  hujung segmen hanya bila tenaga < -30dB. Lepas render, transkrip semula audio akhir (tanpa VAD) dan pastikan setiap ayat lengkap.

**5b. Reduce noise (bila diminta)**: RNNoise `highpass=f=80,arnndn=m=video-kit/models/sh.rnnn:mix=0.9` pada main_audio.wav,
kemudian buang kelewatan 476 sampel (`atrim=start_sample=476,asetpts=N/SR/TB,apad=whole_len=<asal>`) — semak lag = 0.

**6. Output**: MP4 H.264 1080×1920 30fps, AAC 192k, 2-pass, **≤ 80 MB** (kira bitrate ikut tempoh),
`-movflags +faststart`. Hantar dengan SendUserFile (attach) supaya pengguna boleh muat turun, dan commit ke repo.

**7. ZON SELAMAT TIKTOK (WAJIB, pengguna minta)** — 1080×1920:
- Elak: atas y<200 (tab Following/For You), kanan x>940 pada y 700–1650 (butang like/komen/share),
  bawah y>1470 (nama, caption TikTok, lagu). Semua teks penting dalam kotak x 60–940, y 200–1470.
- Ticker y≈285 (247–324), tajuk soft reveal pil y≈375, lebar maks 860px dari x=70, caption `CAP_MAXW=760` & y ≤ 1350.
- Semak dengan gambar overlay zon selamat sebelum hantar.

## Aliran kerja (pipeline)
1. Muat turun Drive: `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`
   (persekitaran `video-property` membenarkan drive.google.com, drive.usercontent.google.com, huggingface).
2. Footage iPhone ialah HDR HLG 4K → tukar ke SDR 1080×1920 30fps (skala DULU baru tonemap, lebih laju):
   `scale=1080:1920:flags=lanczos,fps=30,zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`
   Utama → `work/main.mov` (audio pcm 48k), B-roll → `work/b1.mp4`… ; `work/main_audio.wav` (stereo 48k).
3. Transkrip: `pip install faster-whisper`; `python3 video-kit/transcribe.py audio16.wav work/tr.json`
   (large-v3, bahasa "ms", word_timestamps; beri audio sebagai numpy array — elak ralat `av`).
   Bahagian senyap/meragukan: transkrip semula tanpa VAD untuk kenal pasti perbualan belakang tabir.
4. `WORK=work python3 video-kit/pauses.py` → `work/keep.json` (edit `BASE` = julat sumber yang disimpan).
5. Edit `video-kit/render.py` untuk video baru: senarai `TT` (tajuk ikut masa sumber), `OVL` (fail, saat mula
   dalam klip, mula, tamat masa sumber), `FIX` (pembetulan ejaan), dan penapis perkataan khusus.
   `python3 video-kit/render.py plan` untuk semak, `LIM=750 OUT=t.mov` untuk ujian pendek, kemudian penuh.
6. Encode 2-pass ke ≤80MB. Semak bingkai (contact sheet) sebelum hantar.
   Video pendek (<60s): guna ~10 Mbps untuk kualiti terbaik (masih <80MB).
7. **Caption MESTI bawah dagu, tak boleh kena muka** (pengguna komplen caption sampai ke muka).
   Jalankan `python3 video-kit/chin_track.py work/main.mov work/chin.json` SEBELUM render. render.py baca
   chin.json dan letak setiap perkataan 40px bawah dagu (`CHIN_GAP`) pada saat perkataan itu muncul (tetap,
   tak bergerak sepanjang perkataan), dihadkan y 960–1150. Tanpa chin.json → guna CAP_CY tetap (lalai 1035).
   Semak dengan contact sheet bahawa caption tak menyentuh dagu.
   **KEMAS KINI: pengguna mahu caption STAY (tak bergerak naik-turun antara perkataan).** Guna SATU kedudukan y
   tetap untuk seluruh video (`CAP_FIXED`), di bawah dagu paling rendah. Haar ada bacaan palsu (corak baju) →
   jangan ambil max mentah; semak bingkai dan pilih y sendiri (Bukit Beruang: 1210).
9. **Overlay masuk TEPAT pada perkataan yang disebut**: mula overlay ~0.25s sebelum perkataan (kilat habis bila
   perkataan keluar), guna word timestamps. Dua overlay bersambung (tamat == mula) = potong terus tanpa kilat/bunyi.
8. Kalau pengguna kata "dah cut sendiri / tak perlu cut awkward pause": `keep.json` = `[[0, jumlah_frame]]`.

## Sejarah projek
- `Aiman_Rumah_DurianTunggal_EDIT.mp4` — rumah teres Durian Tunggal (pause dipotong oleh Claude).
- `Aiman_Tanah_TamanKelemak_EDIT.mp4` — tanah 10,000 kps Taman Kelemak Perdana, Alor Gajah (pengguna dah cut sendiri;
  B-roll 2 klip dron DJI, SDR, tak perlu tonemap). Konfigurasi: `video-kit/examples/tanah_taman_kelemak_render.py`.
- `Aiman_Tanah_TamanKelemak_2_EDIT.mp4` — video kedua tanah yang sama (freehold, infra & longkang). Tiada B-roll baru
  diberi → guna semula klip dron d1/d2 Taman Kelemak pada bahagian BERBEZA. Konfigurasi: `video-kit/examples/tanah_taman_kelemak_2_render.py`.
- `Aiman_Rumah_BukitBeruang_EDIT.mp4` — rumah teres setingkat Taman Bunga Raya, Bukit Beruang, Melaka. Pause dipotong
  (rakaman dah padat, hanya ~1s). B-roll 1 klip (bilik, dapur, tandas) → 5 overlay. Tajuk & caption Archivo, bunyi click.
  Shot badan penuh → had bawah caption `CAP_MAX=1300`. Konfigurasi: `video-kit/examples/rumah_bukit_beruang_render.py`.
  Whisper halusinasi "Terima kasih kerana menonton" pada hujung senyap → buang.
- `Aiman_Rumah_BukitBeruang_2_EDIT.mp4` — walkthrough rumah sama (luar → car porch → living → 3 bilik → dapur), 137s.
  Tiada overlay (pengguna minta). Ulangan "Sebab apa Aiman cakap best" ×3 + salah sebut keluasan dibuang, "Siapa yang beli",
  "Okay", ayat dapur separuh dibuang. Pause: union silencedetect -32dB + RMS < -28dB. Tajuk gaya mix (2+4), caption tetap y1290.
  "gaji besi" = GAJI BERSIH (bukan BASIC). Konfigurasi: `video-kit/examples/rumah_bukit_beruang_2_render.py`.
- `Aiman_Rumah_BukitBeruang_2_v2_EDIT.mp4` — video sama diedit semula dengan GAYA TERKINI: ticker promosi + tajuk soft reveal
  kuning (`title_soft.py`, `ticker.py`), zon selamat TikTok, bunyi `smart_glass.wav` (gain 0.32) setiap tajuk masuk, tiada overlay.
  Konfigurasi: `video-kit/examples/rumah_bukit_beruang_2_v2_render.py` (TT = (masa, perkataan kuning, perkataan putih, ayat kecil)).
- `Aiman_Rumah_BukitBeruang_v2_EDIT.mp4` — video Bukit Beruang 1 diedit semula gaya terkini (ticker + soft reveal, tiada caption),
  overlay ikut perkataan, bunyi smart_glass untuk tajuk & overlay. Pause: semua senyap ≥0.30s pada -26dB dipendekkan
  (tinggal 0.12s selepas perkataan, 0.08s sebelum) → 18 potongan; transkrip audio akhir disahkan lengkap.
  Konfigurasi: `video-kit/examples/rumah_bukit_beruang_v2_render.py`.
- `Aiman_Tanah_Lendu_EDIT.mp4` — tanah 2 ekar geran individu, Lendu Melaka (dekat Taman Seri Lendu), 88s. Gaya terkini
  (ticker + soft reveal, 10 tajuk, tiada caption). 3 klip dron DJI (SDR): d3 = kejiranan rumah banglo → masuk pada "dah ada
  2 rumah banglo, dah ada jiran"; d1/d2 = ladang & jalan tanah → "atas ni semua tanah dia", "jalan tar 150 meter", "tanah berbukit".
  Dibuang: ulangan perlahan "Daripada sini… 150 meter" (41–47.6s, suara rendah ~-40dB) dan "…10" tersangkut selepas "20 kaki".
  "MC/MR" sebelum "untuk Melayu Islam" DIKEKALKAN (tak pasti). Whisper: masa mula segmen selepas senyap selalu ~0.5s terlalu awal
  → percaya profil tenaga. Konfigurasi: `video-kit/examples/tanah_lendu_render.py` (+ `_keep.json`, `_tr.json`).
- `Aiman_Tanah_Lendu_2_EDIT.mp4` — video kedua tanah Lendu (67s). Mula dari "Aiman ada sebidang tanah" (buang "Okay" sebelum).
  Dibuang: "Adalah…" tersangkut, ulangan "Okey boleh PM Aiman dekat Lendu Melaka, Alor Gajah" (simpan versi kedua yang kemas).
  Guna semula dron d1/d2/d3 Lendu; d3 (kejiranan) pada "dah ada 2 rumah banglo… jiran" + "perjalanan… banyak rumah".
  Konfigurasi: `video-kit/examples/tanah_lendu_2_render.py`.
- `Aiman_Tanah_Chinchin_EDIT.mp4` — tanah lot (tinggal 1 dari 4 lot) Chinchin, Jasin, Melaka, 6,092 kps, RM120,000, 57s.
  Bunyi HANYA pada overlay (tiada bunyi tajuk). Pengguna beri GAMBAR pelan lot 1–4 → dijadikan klip zoom perlahan atas latar
  kabur (`plan.mp4`, 6s) masuk pada "dulu ada 4 lot". B-roll f2/f3 = dron dengan teks terbenam (Chinchin Jasin / RM120,000 Net).
  Dibuang: belakang tabir "ok takpe cakap je" + "keluasan 6,092" pertama (diulang selepas longkang), penutup diulang "Dan siapa…".
  Hingar latar tinggi (~-38dB) → ambang senyap -28dB. Konfigurasi: `video-kit/examples/tanah_chinchin_render.py`.
- `Aiman_Tanah_Chinchin_2_EDIT.mp4` — video kedua tanah Chinchin (52s). Buang kiraan "1, 2, 3" + "Tanah geran individu" pertama
  (diulang penuh). Gambar pelan lot di TENGAH video (pengguna minta) pada "hanya tinggal 1 lot sahaja". Bahagian loan
  ("boleh buat loan LPPSA dan bank… untuk LPPSA dan loan bank boleh buat loan") DIKEKALKAN penuh (tak pasti ulangan/maksud).
  Guna semula f2/f3/plan.mp4 Chinchin. Konfigurasi: `video-kit/examples/tanah_chinchin_2_render.py`.
- `Aiman_Tanah_SimpangMelimau_EDIT.mp4` — tanah 10,000 kps MCL (Melaka Customary Land) pertanian, Kampung Simpang Melimau,
  Melaka, 61s. 3 klip dron DJI baru (d1 simpang jalan & ladang, d2/d3 kampung belakang ladang). Pengguna minta: JANGAN letak
  overlay semasa dia tunjuk orang kampung lalu naik motor (sumber 6.5–12.6s) — overlay hanya selepas itu.
  Dibuang: "Terima kasih…" halusinasi dalam senyap 16–22s, "mencari tanah dekat Melimau, Melimau mana bu?" + jawapan jurukamera
  (simpan "mencari tanah dekat Kampung Simpang Melimau"). Konfigurasi: `video-kit/examples/tanah_simpang_melimau_render.py`.
  Nota: "MCL" yang Whisper dengar dalam video tanah Melaka = Melaka Customary Land (betul, bukan salah sebut).
- `Aiman_Tanah_SimpangMelimau_2_EDIT.mp4` — video kedua tanah Simpang Melimau (63s), guna semula dron d1/d2/d3.
  Dibuang: penutup pertama yang terhenti ("Okay so mana orang Melaka… Simpang Melimau Melaka") + perbualan dengan jurukamera
  ("Ada pantai adik? Berapa meter?" / "2 kilometer, tengok pakai drone") — simpan "dan apa yang paling best dia berdekatan
  dengan pantai" + penutup penuh. Bunyi dengung ~-30dB "Dan…" (fikir) 32.9–35.1s dibuang. Konfigurasi: `tanah_simpang_melimau_2_render.py`.
- `Aiman_Tanah_SimpangMelimau_3_EDIT.mp4` — video ketiga tanah Simpang Melimau (60s), guna semula dron d1/d2/d3.
  Dibuang: "Apa ayat?" + latihan perlahan + kiraan "2, 3" (0–9.2s), gumam perlahan "berdekatan dengan jalan utama" pertama,
  "kalau berminat" terhenti sebelum "dan apa yang lagi best… pantai". "Berdekatan dengan jalan utama, jalan utama dalam 100 meter"
  = cara cakap biasa (DIKEKALKAN). Konfigurasi: `video-kit/examples/tanah_simpang_melimau_3_render.py`.
- `Aiman_Rumah_TamanMelakaPerdana_Ads45_EDIT.mp4` — IKLAN FACEBOOK 45s (pengguna minta "45 saat sahaja… yang penting saja",
  nampak profesional). Rumah teres setingkat intermediate 4 bilik 20x60, Taman Melaka Perdana, Alor Gajah. Sumber 129s dipilih
  jadi 42.9s cakap + END CARD 2.4s (xfade 0.4s): latar bingkai akhir kabur+gelap, pil "RUMAH TERES 4 BILIK", "PM" kuning /
  "AIMAN" putih besar, CTA "Semak kelayakan anda hari ini.", harga & lokasi. Dibuang (pengguna minta / tak penting): pecah batu,
  tembok & pagar/autogate depan, gerai, "Orang Melayu memang untung…", bahagian sasaran pembeli, belakang tabir.
  "seribu dua ke seribu tiga" = RM1,200–RM1,300 sebulan. B-roll dalaman (b2) pada 20x60 & "4 bilik… tandas". Bunyi hanya overlay.
  Konfigurasi: `video-kit/examples/rumah_taman_melaka_perdana_ads_render.py` (+ `_endcard.py`, `_keep.json`, `_tr.json`).
- `Aiman_Rumah_TamanMelakaPerdana_Full_EDIT.mp4` — versi PENUH TikTok rumah yang sama (78s = 75.4s cakap + end card 3s dengan
  pil kuning "WHATSAPP / CALL 011-2372 7292"). Semua cakap Aiman dikekalkan (termasuk gerai, tembok/autogate, sasaran pembeli);
  dibuang hanya belakang tabir ("Ha? … tapi dia rekod lah", "Lagi ayat apa?", kiraan 1-2-3, "dongak sikit Ibu", "Asal Ibu buat
  empat tau?") + percubaan terhenti "Rumah berdekatan dengan banyak". 12 tajuk, 7 overlay (b3 = luar rumah/porch HLG baru).
  NOISE REDUCTION: RNNoise `arnndn=m=video-kit/models/sh.rnnn:mix=0.9` (+highpass 80) → hingar -45→-60dB, suara kekal.
  ⚠️ arnndn LEWAT 476 sampel (48k) → `atrim=start_sample=476` + apad ke panjang asal, sahkan lag 0 (sync).
  Konfigurasi: `video-kit/examples/rumah_taman_melaka_perdana_full_render.py` (+ `_keep.json`; tr.json sama dengan versi ads).
- `Aiman_Rumah_AlorGajah_Walkthrough_EDIT.mp4` — walkthrough rumah sama (car porch → living → bilik → bilik air → dapur), 107s
  (104.7s cakap + end card WhatsApp). Pengguna: "yang penting dalam video waktu saya bercakap sahaja" → jalan senyap dibuang.
  Keep dibina dari PULAU CAKAP (`rumah_alor_gajah_walkthrough_mkkeep.py`: tenaga > -32dB DAN dalam ±0.25s perkataan Whisper,
  gabung jeda < 0.30s, -0.08s/+0.12s) + julat dikecualikan: "Dengan bulanan seribu ke seri…" tersangkut (0–3.62),
  kiraan jurukamera "2, 3" sebelum "Sekarang" (48–50.70), "Kawasan belah kiri, saya tengok tu je, ok" (88.6–96.88),
  "Gaji bersih RM2,600 dah pun layak bersih" pertama (127.52–132.22; "seribu tiga" habis pada 127.50).
  "Okey" Aiman sendiri sebelum ayat DIKEKALKAN. Overlay guna semula b2/b3 Taman Melaka Perdana. RNNoise seperti 5b.
  Konfigurasi: `video-kit/examples/rumah_alor_gajah_walkthrough_render.py` (+ `_keep.json`, `_tr.json`).
- `Aiman_Tanah_KlebangKecil_EDIT.mp4` — tanah lot jenis bangunan (4 lot, MCL), Klebang Kecil, Melaka, 77s (74.2s + end card).
  4 lot 4,600 kps RM152,000 → terbesar 5,000 kps RM162,000; masuk dari Taman Klebang Jaya. Rakaman padat tanpa ulangan
  (hanya jeda kecil dipotong; `video-kit/mkkeep_islands.py` TH=-30). Pengguna minta: overlay 5–10s setiap satu & bunyi
  overlay = SHUTTER kamera (`sfx/shutter.wav`, gain 0.5) — tukar dari smart_glass untuk video ini. Gambar pelan lot 1–4
  (`examples/tanah_klebang_kecil_pelan.png`) → plan.mov zoom perlahan 9s (scale=-2:3840,crop=2160:3840,zoompan) pada
  "ada 4 lot sahaja… RM152,000". Dron d3 (kejiranan) pada "dah ada rumah taman / lot bungalow" & "orang luar Melaka… 4 lot";
  d2 (tanah & jalan) pada "bebas banjir, hot area". "Encore Kelebang" (kedai?) tak pasti → tak ditulis dalam tajuk.
  "roundabout Melaka" memang dalam sumber. Konfigurasi: `video-kit/examples/tanah_klebang_kecil_render.py`.
- `Aiman_Tanah_KlebangKecil_2_EDIT.mp4` — video kedua tanah Klebang Kecil (66s = 63s + end card). Guna semula d2/d3/plan.mov
  & bunyi shutter (gain 0.5), overlay 5–8s. Dibuang: 2 percubaan "Harga adalah daripada… / harga adalah RM152…" (23.06–27.86,
  simpan versi penuh "…RM152,000 sehingga RM162,000 sahaja") & "Apa yang lagi best, rumah" salah sebut (40.40–42.48).
  "Boleh PM Aiman tengah bandar Melaka…" + "Boleh PM Aiman, Aiman akan bagi detail…" DIKEKALKAN kedua-dua (tak pasti ulangan).
  Konfigurasi: `video-kit/examples/tanah_klebang_kecil_2_render.py`.
- `Aiman_Tanah_KlebangKecil_3_EDIT.mp4` — video ketiga tanah Klebang Kecil (64s = 61s + end card). Pengguna: "mula daripada
  yang saya terus cakap, yang tersekat depan tu cut" → mula-mula buang "Tanah… dekat Kelebang Melaka" (0–3.74), TAPI pengguna
  kemudian kata "depan video tu saya ada cakap sesuatu, bagi saya cakap dulu" → DIPULIHKAN; hanya kiraan "1, 2, 3" jurukamera
  (0–0.80) & jeda 1s selepas "Tanah" dibuang. PENGAJARAN: "tersekat" = buang jeda/gap sahaja, JANGAN buang ayat. Dibuang juga "sebelum sampai dekat TAMAN ni"
  salah sebut (14.28–16.46; simpan "…dekat TANAH ni"). Whisper halusinasi "Terima kasih kerana menonton" pada "Aiman ada".
  Guna semula d2/d3/plan.mov + shutter. Konfigurasi: `video-kit/examples/tanah_klebang_kecil_3_render.py`.
- `Aiman_Rumah_MayangLestari_Jasin_EDIT.mp4` — walkthrough rumah teres setingkat intermediate FULLY FURNISHED, Mayang Lestari,
  Jasin, Melaka (120s = 117.5s + end card). Pengguna: "tanpa overlay, cuma cut gap / awkward pauses sahaja" → tiada ayat dibuang
  (rakaman lancar tanpa ulangan); keep = pulau cakap TH=-32 (hingar rendah ~-60dB), 29 segmen; jalan senyap 21–23s & 75–78s dibuang.
  15 tajuk ikut bilik (ruang tamu, makan, bilik 1–3, bilik air mozek, dapur, dobi), "gaji RM2,600 bersih", full loan.
  "mozak" = MOZEK. Konfigurasi: `video-kit/examples/rumah_mayang_lestari_jasin_render.py`.
- `Aiman_Tanah_PayaMengkuang_BukitRambai_EDIT.mp4` — tanah 2 ekar tepi jalan MCL, geran satu nama, zoning perumahan,
  bukaan 130 kaki × 650 kaki, RM530,000 net, Paya Mengkuang, Bukit Rambai, Melaka (81s = 78.4s + end card). Rakaman lancar,
  tiada ayat dibuang (hanya jeda; "So Aiman ada, so Aiman berada…" dikekalkan). Pengguna minta "setiap video drone 10 saat":
  d1 (tanah & jalan) 10s pada "tanah dia… 2 ekar tepat MCL", d2 (perumahan) 10s pada "belah belakang saya semua ada rumah…
  bebas banjir". Gambar udara sempadan biru (`examples/tanah_paya_mengkuang_pelan.png`) → plan.mov zoom 8.4s pada "bukaan 130 kaki,
  panjang 650 kaki". Bunyi shutter (gain 0.5). Konfigurasi: `video-kit/examples/tanah_paya_mengkuang_render.py`.
- `Aiman_Tanah_PayaMengkuang_BukitRambai_2_EDIT.mp4` — video kedua tanah 2 ekar Paya Mengkuang (75s = 72.2s + end card).
  Pengguna minta REDUCE NOISE angin & "speaker pecah" → rantai kuat: highpass 110Hz ×2 + adeclick + arnndn mix 1.0 + afftdn nr12
  (lewat JUMLAH 1679 sampel, bukan 476 — sahkan lag dengan cross-corr berbanding orig yang di-highpass sama). Angin 0–80Hz -9→-39dB.
  ⚠️ 0–5.6s suara Aiman ("Jalan dah ada, jalan betah dah ada") tenggelam dalam angin → RNNoise penuh MEMADAMKANNYA (-45dB);
  guna rantai lembut (highpass 250 ×2, arnndn mix 0.6, afftdn nr20) untuk bahagian itu + crossfade. Semak tenaga orig vs denoise!
  Skrip: `examples/tanah_paya_mengkuang_2_audio.sh`. Dibuang: "ok, sekejap" belakang tabir (21.70–24.30) & permulaan terhenti
  "Sekolah menengah, sekolah rendah, dan dekat pun" (49.45–52.85; versi penuh selepas "kalau nak cerita tentang kemudahan").
  "Tanah rata… Tanah rata" perlahan DIKEKALKAN. Dron baru d3 (tanah + rumah) + d1/d2/plan.mov video pertama; setiap dron 10s,
  pelan 8s, jarak ≥2s antara overlay (jangan bersambung). Konfigurasi: `video-kit/examples/tanah_paya_mengkuang_2_render.py`.
- `Aiman_Tanah_PayaMengkuang_BukitRambai_3_EDIT.mp4` — video ketiga tanah 2 ekar Paya Mengkuang (72s = 69s + end card).
  Angin kuat lagi → rantai kuat video 2 (`tanah_paya_mengkuang_2_audio.sh`, strong sahaja; semakan tenaga orig vs denoise
  setiap 0.5s: tiada suara dipadam). Rakaman lancar, tiada ayat dibuang (hanya jeda + senyap 58–63.5s). "Infra semua dah lengkap…
  infra semua lengkap" & "panjang dan lebar adalah. Lebar dia dulu…" DIKEKALKAN. Guna semula d1/d2/d3/plan.mov (dron ~10s,
  pelan 9s, jarak ≥2s). Konfigurasi: `video-kit/examples/tanah_paya_mengkuang_3_render.py`.
- `Aiman_Tanah_TamanKelemak_3_EDIT.mp4` — tanah jenis bangunan FREEHOLD 10,000 kps, semua bangsa, depan blok Taman Kelemak
  Perdana, Alor Gajah (57s = 54s + end card). Main 1080×1920 HLG (tiada rotasi). Tiada angin → RNNoise biasa (5b), lag 3 sampel.
  Rakaman lancar, tiada ayat dibuang ("infra dah ada… longkang dengan infra dah ada" DIKEKALKAN). 2 gambar: MyLot garisan biru
  (`examples/tanah_taman_kelemak_3_mylot.png`, pada "diukur… lebar belah sini, ke belakang mengecil") & foto dron garisan oren
  (`_dron_garisan.jpg`, pada "depan blok taman, ini tanah dia") → zoom `scale=2160:3840:force_original_aspect_ratio=increase,crop`.
  2 dron baru (d1 23s sepanjang taman, d2 8.7s). Shutter. Konfigurasi: `video-kit/examples/tanah_taman_kelemak_3_render.py`.
- Kalau pengguna kata "masukkan overlay" tanpa beri B-roll: guna B-roll lokasi yang sama dari projek sebelum (semak transkrip lokasi dulu).

Font: Montserrat, Libre Caslon Text, Archivo Expanded, Bebas Neue (OFL) dalam `video-kit/fonts/`.
Persediaan: `pip install faster-whisper "opencv-python-headless<5" fonttools brotli`.
