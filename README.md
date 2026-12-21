# StensilKu

Alat web untuk menjana stensil solder paste dan jig daripada PCB KiCad, untuk mesin laser yang menggunakan RDWorks.

**Guna terus:** https://stensilku.github.io

## Apa yang ia buat

1. Import fail `.kicad_pcb` (KiCad 6–9) atau DXF F.Paste dan Edge.Cuts.
2. Kecilkan pad (dengan window-pane untuk pad besar), sama ada ikut jarak (mm setiap sisi) atau ikut peratus, dengan had bukaan minimum.
3. Jana stensil (filem Mylar) yang saiznya mengikut Edge.Cuts ditambah margin, atau saiz tetap.
4. Jana tapak perspeks dan locator PCB yang sama saiz, dengan lubang penjajaran, poket PCB dan takuk jari.
5. Panel N × M untuk berbilang PCB, dan corak ujian kalibrasi.
6. Cetak PDF 1:1 untuk semak, dan senarai projek terkini dalam pelayar.
7. Export ZIP dalam format DXF, SVG, PLT (HPGL) dan/atau G-code (GRBL): stensil, tapak, locator, satu fail semua-dalam-satu, dan `BACA.txt`.

## Tempahan

Pelanggan tanpa mesin laser boleh menempah plat dari bahagian 7. Penerima tempahan ialah skrip Google Apps Script dalam `apps-script/`; lihat `apps-script/PASANG.md` untuk memasangnya dan menetapkan `ORDER_URL`.

## Layer dalam RDWorks

| Warna | Layer | Mod |
|---|---|---|
| Merah | PAD_SCAN | Scan |
| Biru | POTONG | Cut |
| Hijau | RUJUKAN_PCB | Scan ringan atau padam |

Import dengan unit mm dan skala 1:1.

## Keluarkan versi baharu

Tukar nombor versi di **empat** tempat, kemudian push:

1. `index.html`: lencana di header dan footer (`v1.x.x`)
2. `index.html`: `const VERSION = 'v1.x.x'`
3. `sw.js`: `const VERSION = 'v1.x.x'`
4. `version.json`: `version` dan `notes` (ringkasan yang dipaparkan dalam notifikasi)

Pengguna yang sedang membuka StensilKu akan nampak notifikasi "Versi baharu tersedia" dengan butang **Muat semula**.

Dibina oleh 9M2IBR.
