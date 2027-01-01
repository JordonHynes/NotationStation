// Notation Station offline support.
// The page itself: network first (so you get the newest version), the last copy when there's no connection.
// The app's files under assets/ (the app, the sounds, the importers, PDF): their names change with every build, so a
// copy is always right: taken from the cache first. When a new version is installed it fetches every file the app can
// load (assets.json), so Guitar Pro import, PDF and the sounds work offline even if you never used them online, and
// it drops the old versions' files.
// The same file runs the stable site (notationstation.ca/) and the beta (notationstation.ca/beta/): each keeps its own
// cache, and the stable one leaves everything under /beta/ alone.
// One worker for the whole site: the front page at its root and the app in app/ (docs/site-move.md). Offline, a page
// under app/ is the app; any other page it has no copy of goes on to the app (an old home-screen icon opens the root).
const SCOPE = self.registration.scope;
const BETA_DIR = new URL('beta/', SCOPE).href;
const APP = new URL('app/', SCOPE).href, ASSETS = new URL('app/assets/', SCOPE).href, OLD_ASSETS = new URL('assets/', SCOPE).href;
const IS_BETA = /\/beta\/$/.test(SCOPE);
const CACHE = IS_BETA ? 'chartsmith-beta' : 'chartsmith';

async function fileList() {
  const r = await fetch(new URL('assets.json', APP).href, { cache: 'no-store' });
  if (!r.ok) throw new Error('no assets.json');
  return (await r.json()).map((f) => new URL(f, APP).href);
}
async function precache() {
  const c = await caches.open(CACHE), list = await fileList();
  // the page itself too: the first visit loaded it before this worker was running
  const page = new URL('index.html', APP).href, res0 = await fetch(page, { cache: 'no-store' });
  if (res0.ok) await c.put(page, res0);
  for (const u of list) {
    if (await c.match(u)) continue;
    const res = await fetch(u);
    if (res.ok) await c.put(u, res);
  }
  return list;
}
self.addEventListener('install', (e) => {
  self.skipWaiting();
  // waits until every file is in (so a version is never half there offline); a failed fetch still installs
  e.waitUntil(precache().catch(() => {}));
});
self.addEventListener('activate', (e) => e.waitUntil((async () => {
  await self.clients.claim();
  try {   // drop the files of older versions
    const keep = new Set(await fileList()), c = await caches.open(CACHE);
    for (const req of await c.keys()) if ((req.url.startsWith(ASSETS) && !keep.has(req.url)) || req.url.startsWith(OLD_ASSETS)) await c.delete(req);
    // (and the app's page as it was kept at the root before it moved to app/)
    for (const u of [SCOPE, new URL('index.html', SCOPE).href]) {
      const old = await c.match(u); if (old && (await old.clone().text()).includes('id="score"')) await c.delete(u);
    }
  } catch { /* offline: tidy up next time */ }
})()));
self.addEventListener('fetch', (e) => {
  const req = e.request;
  // Android: a file shared to the installed app (share sheet) is kept for the page, which opens it
  if (req.method === 'POST' && req.url.split('?')[0] === new URL('share-target', SCOPE).href) {
    e.respondWith((async () => {
      try {
        const f = (await req.formData()).get('song');
        if (f && typeof f !== 'string') await (await caches.open(CACHE)).put(new URL('received-file', SCOPE).href, new Response(f, { headers: { 'x-name': encodeURIComponent(f.name), 'content-type': f.type || 'application/octet-stream' } }));
      } catch { /* nothing usable: the page says so */ }
      return Response.redirect(new URL('?received=1', APP).href, 303);
    })());
    return;
  }
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin || req.url.endsWith('version.json') || req.url.endsWith('assets.json')) return;
  if (!IS_BETA && req.url.startsWith(BETA_DIR)) return;   // the beta's pages and files are the beta's business
  if (req.url.startsWith(ASSETS)) {
    e.respondWith(caches.open(CACHE).then((c) => c.match(req, { ignoreSearch: true }).then((hit) => hit || fetch(req).then((res) => { if (res.ok) c.put(req, res.clone()); return res; }))));
    return;
  }
  e.respondWith(
    fetch(req).then((res) => { if (res.ok) { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(req, copy)); } return res; })
      .catch(() => caches.open(CACHE).then(async (c) => {
        if (req.url.startsWith(APP)) return (await c.match(req, { ignoreSearch: true })) || c.match(new URL('index.html', APP).href);
        const r = await c.match(req, { ignoreSearch: true });
        return r || (req.mode === 'navigate' ? Response.redirect(APP, 302) : Response.error());   // offline with no copy: on to the app
      }))
  );
});
// build myd22sev
