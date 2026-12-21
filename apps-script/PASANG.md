# Pasang penerima tempahan StensilKu

Butang **Hantar tempahan** di StensilKu menghantar ZIP dan butiran pesanan ke skrip Google Apps Script ini. Skrip itu menyimpan ZIP di Google Drive, merekod tempahan dalam Google Sheet, dan menghantar emel (dengan lampiran ZIP) ke semua alamat dalam senarai `EMAILS`.

## Langkah (sekali sahaja, ~5 minit)

1. Buka **Google Sheets**, buat sheet baharu, namakan contohnya **StensilKu Tempahan**.
2. **Extensions → Apps Script**. Padam kod asal, tampal seluruh isi `Code.gs`, tekan **Save**.
3. Semak senarai `EMAILS` di baris atas. Tambah alamat lain, satu setiap baris dalam petikan, contohnya `'emel.kedua@gmail.com',`.
4. Pilih fungsi **ujiKebenaran** dan tekan **Run**. Benarkan akses (Drive, Sheets, Gmail) bila diminta.
5. **Deploy → New deployment → Web app**:
   - *Execute as*: **Me**
   - *Who has access*: **Anyone**
   - Tekan **Deploy** dan salin **Web app URL** (berakhir dengan `/exec`).
6. Dalam `index.html`, set `const ORDER_URL` kepada URL itu dan push ke GitHub. (Sudah ditetapkan sejak v2.11.3.)

> Jika akaun sekolah (kusess.edu.my) tidak membenarkan *Anyone* bagi web app, buat langkah 1–5 dengan akaun Gmail peribadi. Emel tetap dihantar ke semua alamat dalam `EMAILS`.

## Menukar kod skrip

Selepas mengubah `Code.gs`: **Deploy → Manage deployments → Edit (pensel) → Version: New version → Deploy**. URL kekal sama.

## Harga

Harga dikira dalam pelayar, dalam `index.html` pada objek `PRICE`:

```js
const PRICE = { stensil:{base:10, cm2:0.10, pad:0.05}, tapak:{base:2, cm2:0.05}, locator:{base:2, cm2:0.05}, min:15, pos:8 };
```

Harga itu anggaran untuk pelanggan; sahkan harga akhir semasa menghubungi mereka.
