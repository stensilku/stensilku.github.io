# Changelog

## v2.11.3 — 2026-12-21
- `ORDER_URL` ditetapkan kepada web app Apps Script; butang **Hantar tempahan** kini aktif.

## v2.11.2 — 2026-12-21
- Pendekkan sahaja: arah dibetulkan. Pad kini dipendekkan dari **hujung dalam** (arah ke badan komponen); hujung luar dan lebar kekal.

## v2.11.1 — 2026-12-21
- Pendekkan sahaja: pad kini dipendekkan dari **hujung luar** sahaja (arah keluar dari pusat komponen); hujung dalam dan lebar kekal.
- Tetapan baharu **Pendekkan (%)** khusus untuk komponen ini, lalai 20% panjang pad, berasingan daripada nilai pengecilan umum.

## v2.11.0 — 2026-12-21
- Pilihan baharu **Pendekkan sahaja (lebar pad kekal)** di bahagian 2. Untuk komponen yang dipilih (lalai `U*, Q*, J*, USB*`), pad hanya dipendekkan di kedua-dua hujung sepanjang paksi panjangnya; lebar tidak dikecilkan. Pad yang dipusing juga disokong.
- Menggunakan nilai pengecilan yang sama (mm setiap hujung atau % panjang) dan menghormati bukaan minimum. Pad hampir segi empat (nisbah < 1.2) dikecilkan seperti biasa.
- Memerlukan fail .kicad_pcb kerana perlu rujukan komponen.

## v2.10.3 — 2026-12-21
- Berdasarkan tangkapan skrin RDWorks V8.01.54 (RDC6442S): layer merah = Laser Scan, biru = Laser Cut. Lalai kini pad **merah** dan ditulis dahulu; POTONG (Edge.Cuts, lubang, poket) **biru**.
- Tetapan Warna layer yang tersimpan daripada v2.10.0–v2.10.2 ditukar sekali kepada lalai baharu.

## v2.10.2 — 2026-12-21
- DXF dan PLT: susunan layer ditukar. POTONG (Edge.Cuts/bingkai, lubang, poket) kini layer pertama, diikuti PAD_SCAN dan RUJUKAN_PCB. RDWorks membaca layer pertama sebagai Cut dan layer seterusnya sebagai Scan.

## v2.10.1 — 2026-12-21
- Pilihan baharu **Pisahkan Scan dan Cut** di bahagian Export: plat stensil dieksport sebagai dua fail, `_SCAN` (pad sahaja) dan `_CUT` (Edge.Cuts/bingkai dan lubang sahaja), supaya mod setiap fail boleh ditetapkan berasingan dalam RDWorks.

## v2.10.0 — 2026-12-21
- Warna layer DXF/SVG ditukar: PAD_SCAN kini **biru** (Scan), POTONG (Edge.Cuts/bingkai, lubang pin, poket) kini **merah** (Cut). Susunan lama menyebabkan RDWorks memotong pad dan scan bingkai.
- Tetapan baharu **Warna layer** di bahagian Export untuk memilih susunan lama (pad merah, potong biru).
- BACA.txt, nota layer RDWorks, panduan langkah 5 dan ilustrasi `layer.jpg` dikemas kini.
- Nota: DXF tidak membawa mod Scan/Cut; RDWorks menetapkannya mengikut warna layer.

## v2.9.1 — 2026-12-21
- Tempahan: spesifikasi bahan dinyatakan. Stensil Mylar 6 mil (0.15 mm); tapak dan locator perspeks 1 mm, sesuai untuk PCB 1.2 mm. Ketebalan PCB lain dinyatakan dalam Catatan.
- Baris harga dan emel tempahan kini menyebut ketebalan bahan.

## v2.9.0 — 2026-12-21
- Bahan stensil dinamakan semula: "mika" ditukar kepada **Mylar** (PET separa lutsinar) dalam app, panduan, fail export (nota dan PDF) dan tempahan.
- Butang pantas export: Mylar / Perspeks / Semua.
- Tips bahan: Mylar 0.1–0.15 mm; polyimide (Kapton) juga boleh.
- Ilustrasi `bahan.jpg` dilukis semula dengan label Mylar.

## v2.8.2 — 2026-12-21
- Harga tempahan tapak dan locator perspeks ditukar kepada RM2 + RM0.05 × luas (cm²). Sebelum ini RM8 + RM0.08 × luas.

## v2.8.1 — 2026-12-21
- Panduan 1: bahagian baharu "Kenapa buat stensil sendiri?" dengan 10 sebab, diletakkan sebelum langkah-langkah.

## v2.8.0 — 2026-12-21
- Panduan dipecahkan kepada dua halaman: `panduan-buat.html` (Panduan 1) dan `panduan-guna.html` (Panduan 2). Halaman utama hanya memaparkan dua kad pautan.
- Setiap halaman panduan ada pautan ke aplikasi dan ke panduan yang satu lagi.
- Service worker menyimpan kedua-dua halaman panduan dan 18 imej untuk kegunaan tanpa internet, dan setiap halaman disimpan di bawah namanya sendiri.

## v2.7.3 — 2026-12-21
- Panduan 2, langkah 4 (sapu paste): ilustrasi baharu — stensil, locator dan tapak sama saiz; pita kapton hanya di tepi atas sebagai engsel.
- Panduan 2, langkah 5 (angkat stensil): ilustrasi baharu — stensil dibuka pada engsel pita yang dilekat pada stensil dan locator, PCB dalam locator.
- Teks engsel dipulihkan: tepi atas stensil dilekat pada locator dengan pita kapton sebagai engsel.

## v2.7.2 — 2026-12-21
- Panduan 2, langkah 3: ilustrasi dan teks dibetulkan. Stensil diturunkan lurus ke pin dowel dan tepi atas dilekat dengan pita kapton (bukan engsel buka-tutup).
- Teks lain yang menyebut engsel dikemas kini.

## v2.7.1 — 2026-12-21
- Panduan 2, langkah 3 (Turunkan stensil): ilustrasi engsel dilukis semula — stensil separuh terbuka dengan pita kapton di tepi atas, diturunkan ke atas PCB.

## v2.7.0 — 2026-12-21
- 10 ilustrasi vektor yang tinggal diganti dengan imej lukisan tangan: import, pad, kalibrasi, plat, layer, bahan, semak, paste, kanta, letak. Kesemua 18 langkah panduan kini dalam satu gaya.

## v2.6.0 — 2026-12-21
- 8 langkah panduan kini menggunakan ilustrasi lukisan tangan (imej JPG dalam `img/panduan/`): potong, pasang jig, engsel, masukkan PCB, sapu paste, angkat stensil, reflow, cuci.
- `img/panduan/PROMPT.md`: prompt untuk menghasilkan 10 imej yang tinggal dalam gaya yang sama.

## v2.5.0 — 2026-12-21
- Semua 18 ilustrasi panduan dilukis semula dalam gaya isometrik 3D: plat berketebalan dan berbayang, mika lutsinar, PCB dengan komponen, pin dowel, kepala laser, penyapu, dan label penunjuk bergaris.

## v2.4.0 — 2026-12-21
- Panduan dipecahkan kepada dua, setiap satu dengan 9 langkah bergambar, tips dan jadual masalah sendiri:
  - Panduan 1: Buat stensil sendiri (fail, laraskan pad, kalibrasi, plat, layer laser, bahan, potong, semak, pasang jig) dengan nota keselamatan.
  - Panduan 2: Guna stensil (sediakan paste, pasang PCB, sapu, angkat, semak, letak komponen, profil reflow, cuci).
- 8 ilustrasi baharu.

## v2.3.0 — 2026-12-21
- Panduan penggunaan bergambar (pautan "Panduan" di header): 10 langkah dari import hingga cuci stensil, dengan ilustrasi gaya manual produk.
- Tips penggunaan dan jadual masalah & penyelesaian.

## v2.2.0 — 2026-12-21
- Bahagian 7 "Tempah stensil": pilih stensil, tapak dan/atau locator, kuantiti, anggaran harga langsung (saiz plat, bilangan pad, item, caj minimum, pos), dan borang pelanggan.
- Tempahan dihantar ke Google Apps Script (apps-script/Code.gs): ZIP DXF disimpan ke Drive, direkod dalam Google Sheet dan diemel dengan lampiran. Pasang: apps-script/PASANG.md.

## v2.1.1 — 2026-12-21
- Betulkan paparan telefon: tajuk setiap bahagian kini berada di dalam kad (sebelum ini terkeluar di Safari iPhone).
- Kotak pilihan di sebelah label lebih lebar supaya teks tidak terpotong.

## v2.1.0 — 2026-12-21
- Cetak 1:1 (PDF): satu halaman setiap plat yang dipilih, saiz kertas A4/A3/Letter, pilihan hitam putih, dan pembaris 50 mm untuk semak skala cetakan.
- Projek terkini: 8 projek terakhir disimpan dalam pelayar (fail PCB, peranan layer, tetapan, pad dibuang, pin-in-paste). Klik Buka untuk sambung kerja.

## v2.0.0 — 2026-12-21
- Window-pane: pad besar (lalai ≥ 2 mm) dipecahkan kepada grid petak ikut liputan % (lalai 60%) dan saiz petak.
- Panel: susun N × M salinan PCB dengan jarak boleh diubah dalam satu stensil, tapak dan locator.
- Corak ujian kalibrasi (tab Ujian): pad 0.2–1.0 mm segi empat dan bulat, pin pic halus 0.4–0.8 mm, ujian kerf 10 mm, dengan label ukiran.

## v1.9.0 — 2026-12-21
- Pilih plat untuk dimuat turun (stensil, tapak, locator, semua-dalam-satu) dengan butang pantas Mika / Perspeks / Semua.
- Jika hanya satu fail dipilih, ia dimuat turun terus tanpa ZIP.

## v1.8.0 — 2026-12-21
- Export G-code untuk laser GRBL (LaserGRBL, LightBurn): scan pad dengan sela boleh diubah, kemudian lubang dan poket, bingkai luar terakhir.
- Tetapan kuasa %, laju mm/min dan bilangan laluan berasingan untuk scan pad, potong mika dan potong perspeks; mod M4/M3 dan S maksimum.
- Anggaran masa dalam setiap fail .gcode.

## v1.7.0 — 2026-12-21
- Format export baharu: SVG (LightBurn, LaserGRBL, Inkscape; unit mm) dan PLT/HPGL (RDWorks; pen 1 = pad, 2 = potong, 3 = rujukan). Pilih satu atau lebih; setiap format dalam folder sendiri dalam ZIP.

## v1.6.0 — 2026-12-21
- Butang Export tetapan dan Import tetapan (fail `.json`): semua tetapan, pad yang dibuang dan pilihan pin-in-paste.

## v1.5.0 — 2026-12-21
- Pilih bucu plat yang dibulatkan (atas kiri/kanan, bawah kiri/kanan). Lalai: bucu atas tajam supaya stensil mudah dilekat dengan pita, bucu bawah bulat.

## v1.4.0 — 2026-12-21
- Pin-in-paste untuk pad THT (cth kaki shield USB-C): pilih semua, ikut rujukan (`J1, USB*`), atau klik pad THT bergaris biru pada pratonton.
- Bukaan pin-in-paste ikut saiz pad tembaga dan boleh dibesarkan (lalai 0.1 mm setiap sisi); ia tidak dikecilkan bersama pad SMD.

## v1.3.0 — 2026-12-21
- Buang pad yang tidak perlu: klik pad pada pratonton Stensil atau Susunan untuk buang/pulihkan, dengan butang "Pulihkan semua pad".
- Abaikan komponen ikut rujukan KiCad, contohnya `J1, J2, TP*` (sokong `*`).
- Label pada pratonton menunjukkan rujukan dan nombor pad bila tetikus di atas pad.

## v1.2.0 — 2026-12-21
- Kelegaan poket locator lebih mudah dilaraskan: slider, pratetap Ketat 0.1 / Sederhana 0.2 / Longgar 0.35 mm, dan paparan saiz poket sebenar.
- Kelegaan lalai dinaikkan kepada 0.2 mm setiap sisi supaya PCB lebih mudah masuk.

## v1.1.0 — 2026-12-21
- Notifikasi bila ada versi baharu, dengan butang Muat semula.
- Service worker: StensilKu boleh digunakan tanpa internet selepas dibuka sekali.
- Bayang PCB: bentuk papan dan pad asal dipaparkan di bawah stensil, tapak dan locator.

## v1.0.0 — 2026-12-21
- Import `.kicad_pcb` (KiCad 6–9) atau DXF F.Paste dan Edge.Cuts.
- Kecilkan pad ikut jarak atau peratus, dengan had bukaan minimum.
- Jana stensil, tapak dan locator perspeks dengan lubang penjajaran, poket PCB dan takuk jari.
- Export ZIP dengan DXF untuk RDWorks (PAD_SCAN, POTONG, RUJUKAN_PCB).
- Tema ala Murai Net dalam warna tembaga, dengan mod terang/gelap.
- Favicon dan ikon aplikasi (PWA manifest, ikon iPhone/Android).
