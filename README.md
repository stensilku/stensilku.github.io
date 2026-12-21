# StensilKu

Alat web untuk menjana stensil solder paste dan jig daripada PCB KiCad, untuk mesin laser yang menggunakan RDWorks.

**Guna terus:** https://stensilku.github.io

## Apa yang ia buat

1. Import fail `.kicad_pcb` (KiCad 6–9) atau DXF F.Paste dan Edge.Cuts.
2. Kecilkan pad, sama ada ikut jarak (mm setiap sisi) atau ikut peratus, dengan had bukaan minimum.
3. Jana stensil (filem mika) yang saiznya mengikut Edge.Cuts ditambah margin, atau saiz tetap.
4. Jana tapak perspeks dan locator PCB yang sama saiz, dengan lubang penjajaran, poket PCB dan takuk jari.
5. Export ZIP yang mengandungi DXF stensil, tapak, locator, satu fail semua-dalam-satu, dan `BACA.txt`.

## Layer dalam RDWorks

| Warna | Layer | Mod |
|---|---|---|
| Merah | PAD_SCAN | Scan |
| Biru | POTONG | Cut |
| Hijau | RUJUKAN_PCB | Scan ringan atau padam |

Import dengan unit mm dan skala 1:1.

Dibina oleh 9M2IBR.
