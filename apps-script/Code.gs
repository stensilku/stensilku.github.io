/**
 * StensilKu — penerima tempahan (Google Apps Script)
 * Menerima tempahan dari stensilku.github.io, menyimpan ZIP ke Google Drive,
 * merekod dalam Google Sheet, dan menghantar emel berserta lampiran ZIP.
 *
 * Cara pasang: lihat apps-script/PASANG.md
 */
// Emel penerima tempahan. Tambah seberapa banyak alamat, satu dalam setiap petikan.
const EMAILS = [
  'ibrahim.kadri@kusess.edu.my',
  // 'emel.kedua@gmail.com',
];
const SHEET_NAME = 'Tempahan';                  // nama tab dalam Google Sheet
const FOLDER_NAME = 'StensilKu Tempahan';       // folder Drive untuk fail ZIP
const MAX_BYTES = 15 * 1024 * 1024;             // had saiz ZIP (15 MB)
// Hantar emel pengesahan kepada pelanggan? Dimatikan secara lalai supaya
// skrip ini tidak boleh disalah guna untuk menghantar emel ke alamat sembarangan.
const SEND_CONFIRMATION = false;

const HEADERS = ['Masa', 'ID', 'Nama', 'Telefon', 'Emel', 'Alamat', 'Item', 'Kuantiti',
  'Saiz plat (mm)', 'Pad', 'Jumlah (RM)', 'Catatan', 'Fail ZIP', 'Status'];

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    const o = d.order || {};
    if (!o.name || !o.phone || !o.address) return out_({ ok: false, error: 'Nama, telefon dan alamat diperlukan.' });
    const bytes = Utilities.base64Decode(String(d.zip || ''));
    if (!bytes.length || bytes.length > MAX_BYTES) return out_({ ok: false, error: 'Fail ZIP tidak sah atau terlalu besar.' });

    const id = String(o.id || ('SK-' + Date.now())).replace(/[^A-Za-z0-9-]/g, '').slice(0, 40);
    const zip = Utilities.newBlob(bytes, 'application/zip', id + '.zip');
    const file = folder_().createFile(zip);

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
    if (sh.getLastRow() === 0) { sh.appendRow(HEADERS); sh.setFrozenRows(1); }
    sh.appendRow([new Date(), id, clip_(o.name), "'" + clip_(o.phone), clip_(o.email), clip_(o.address, 500),
      clip_(o.items), Number(o.qty) || 1, clip_(o.plate), Number(o.pads) || 0, Number(o.total) || 0,
      clip_(o.notes, 1000), file.getUrl(), 'Baru']);

    const rows = (o.lines || []).map(function (l) {
      return '<tr><td>' + esc_(l[0]) + '</td><td style="text-align:right">RM ' + esc_(l[1]) + '</td></tr>';
    }).join('');
    const html =
      '<h2 style="font-family:sans-serif">Tempahan StensilKu ' + esc_(id) + '</h2>' +
      '<table style="font-family:sans-serif;border-collapse:collapse" cellpadding="4">' +
      '<tr><td><b>Nama</b></td><td>' + esc_(o.name) + '</td></tr>' +
      '<tr><td><b>Telefon</b></td><td>' + esc_(o.phone) + '</td></tr>' +
      '<tr><td><b>Emel</b></td><td>' + esc_(o.email) + '</td></tr>' +
      '<tr><td><b>Alamat pos</b></td><td>' + esc_(o.address).replace(/\n/g, '<br>') + '</td></tr>' +
      '<tr><td><b>Item</b></td><td>' + esc_(o.items) + ' × ' + esc_(o.qty) + ' set</td></tr>' +
      '<tr><td><b>Plat</b></td><td>' + esc_(o.plate) + ' mm · ' + esc_(o.pads) + ' pad</td></tr>' +
      '<tr><td><b>Catatan</b></td><td>' + esc_(o.notes) + '</td></tr></table>' +
      '<h3 style="font-family:sans-serif">Harga</h3><table style="font-family:sans-serif" cellpadding="4">' + rows +
      '<tr><td><b>Jumlah</b></td><td style="text-align:right"><b>RM ' + esc_(o.total) + '</b></td></tr></table>' +
      '<p style="font-family:sans-serif">Fail ZIP dilampirkan dan juga disimpan di Drive: ' + file.getUrl() + '</p>';

    const mail = { to: EMAILS.filter(String).join(','), subject: 'Tempahan StensilKu ' + id + ' - ' + clip_(o.name, 60), htmlBody: html, attachments: [zip] };
    if (isEmail_(o.email)) mail.replyTo = o.email;
    MailApp.sendEmail(mail);

    if (SEND_CONFIRMATION && isEmail_(o.email)) {
      MailApp.sendEmail({ to: o.email, subject: 'Tempahan StensilKu ' + id + ' diterima',
        htmlBody: '<p>Terima kasih, ' + esc_(o.name) + '. Tempahan anda (' + esc_(id) + ') telah diterima. ' +
          'Anggaran harga: RM ' + esc_(o.total) + '. Kami akan menghubungi anda untuk pengesahan dan pembayaran.</p>' });
    }
    return out_({ ok: true, id: id });
  } catch (err) {
    return out_({ ok: false, error: String(err && err.message || err) });
  }
}

function doGet() { return out_({ ok: true, app: 'StensilKu tempahan' }); }

function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function folder_() { const it = DriveApp.getFoldersByName(FOLDER_NAME); return it.hasNext() ? it.next() : DriveApp.createFolder(FOLDER_NAME); }
function clip_(s, n) { return String(s == null ? '' : s).slice(0, n || 200); }
function esc_(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
function isEmail_(s) { return /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(String(s || '')); }

/** Jalankan sekali dari editor untuk memberi kebenaran (Drive, Sheet, Gmail). */
function ujiKebenaran() { folder_(); SpreadsheetApp.getActiveSpreadsheet(); MailApp.getRemainingDailyQuota(); }
