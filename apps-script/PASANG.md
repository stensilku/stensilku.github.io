# Pasang penerima tempahan StensilKu

Butang **Hantar tempahan** di StensilKu menghantar ZIP dan butiran pesanan ke skrip Google Apps Script ini. Skrip itu menyimpan ZIP di Google Drive, merekod tempahan dalam Google Sheet, dan menghantar emel (dengan lampiran ZIP) ke `ibrahim.kadri@kusess.edu.my`.

## Langkah (sekali sahaja, ~5 minit)

1. Buka **Google Sheets**, buat sheet baharu, namakan contohnya **StensilKu Tempahan**.
2. **Extensions → Apps Script**. Padam kod asal, tampal seluruh isi `Code.gs`, tekan **Save**.
3. Semak `EMAIL` di baris atas. Tukar jika mahu emel lain.
4. Pilih fungsi **ujiKebenaran** dan tekan **Run**. Benarkan akses (Drive, Sheets, Gmail) bila diminta.
5. **Deploy → New deployment → Web app**:
   - *Execute as*: **Me**
   - *Who has access*: **Anyone**
   - Tekan **Deploy** dan salin **Web app URL** (berakhir dengan `/exec`).
6. Dalam `index.html`, cari `const ORDER_URL = '';` dan tampal URL itu di antara tanda petik. Push ke GitHub.

> Jika akaun sekolah (kusess.edu.my) tidak membenarkan *Anyone* bagi web app, buat langkah 1–5 dengan akaun Gmail peribadi. Emel tetap dihantar ke alamat dalam `EMAIL`.

## Menukar kod skrip

Selepas mengubah `Code.gs`: **Deploy → Manage deployments → Edit (pensel) → Version: New version → Deploy**. URL kekal sama.

## Harga

Harga dikira dalam pelayar, dalam `index.html` pada objek `PRICE`:

```js
const PRICE = { stensil:{base:10, cm2:0.10, pad:0.05}, tapak:{base:8, cm2:0.08}, locator:{base:8, cm2:0.08}, min:15, pos:8 };
```

Harga itu anggaran untuk pelanggan; sahkan harga akhir semasa menghubungi mereka.
