/* StensilKu service worker: simpan aplikasi untuk kegunaan tanpa internet.
   Setiap kali VERSION ditukar, pelayar mengesan sw.js baharu dan halaman memaparkan notifikasi kemas kini. */
const VERSION = 'v2.10.2';
const CACHE = 'stensilku-' + VERSION;
const IMG = ['import', 'pad', 'kalibrasi', 'plat', 'layer', 'bahan', 'semak', 'potong', 'jig',
  'paste', 'masuk', 'engsel', 'sapu', 'angkat', 'kanta', 'letak', 'reflow', 'cuci'].map(n => 'img/panduan/' + n + '.jpg');
const CORE = ['./', 'index.html', 'panduan-buat.html', 'panduan-guna.html', 'manifest.webmanifest', 'favicon.svg', 'favicon.ico',
  'apple-touch-icon.png', 'icon-192.png', 'icon-512.png', 'icon-maskable-512.png', ...IMG];
const CDN = ['https://cdn.jsdelivr.net/npm/clipper-lib@6.4.2/clipper.js'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(async c => {
    await c.addAll(CORE);
    await Promise.all(CDN.map(u => fetch(u, { mode: 'cors' }).then(r => r.ok && c.put(u, r)).catch(() => {})));
  }));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('stensilku-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('message', e => { if (e.data === 'SKIP_WAITING') self.skipWaiting(); });

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Fail versi sentiasa dari rangkaian
  if (url.pathname.endsWith('/version.json')) return;
  // Halaman: rangkaian dahulu, jatuh balik ke cache bila tiada internet
  if (req.mode === 'navigate') {
    const page = /\/panduan-(buat|guna)\.html$/.test(url.pathname) ? url.pathname.split('/').pop() : 'index.html';
    e.respondWith(fetch(req).then(r => {
      const copy = r.clone(); caches.open(CACHE).then(c => c.put(page, copy)); return r;
    }).catch(() => caches.match(page).then(r => r || caches.match('index.html')).then(r => r || caches.match('./'))));
    return;
  }
  // Fail lain: cache dahulu, kemudian rangkaian (dan simpan)
  e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(r => {
    if (r && (r.ok || r.type === 'opaque') && (url.origin === location.origin || /jsdelivr|googleapis|gstatic/.test(url.host))) {
      const copy = r.clone(); caches.open(CACHE).then(c => c.put(req, copy));
    }
    return r;
  })));
});
