// Notation Station offline support: always try the network first (so you get the newest version),
// and fall back to the last copy when there's no connection.
// The same file runs the stable app (notationstation.ca/) and the beta (notationstation.ca/beta/): each keeps its own
// cache, and the stable one leaves everything under /beta/ alone.
const SCOPE = self.registration.scope;
const BETA_DIR = new URL('beta/', SCOPE).href;
const IS_BETA = /\/beta\/$/.test(SCOPE);
const CACHE = IS_BETA ? 'chartsmith-beta' : 'chartsmith';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin || req.url.endsWith('version.json')) return;
  if (!IS_BETA && req.url.startsWith(BETA_DIR)) return;   // the beta's pages and files are the beta's business
  e.respondWith(
    fetch(req).then((res) => { if (res.ok) { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(req, copy)); } return res; })
      .catch(() => caches.open(CACHE).then((c) => c.match(req, { ignoreSearch: true }).then((r) => r || c.match(new URL('index.html', SCOPE).href))))
  );
});
