// Film Diary offline helper: keeps a copy of the app and its data so it opens without internet.
// Network first, so a new version or a new film on GitHub is picked up whenever you're online.
const CACHE = "film-diary-shell-v8";
const FILES = ["./", "./index.html", "./manifest.webmanifest",
  "./entries.json", "./new.json", "./lists.json", "./watchlist.json", "./rated.json", "./sync.json",
  "./picks.json", "./cinema.json", "./analysis.json",
  "./icons/icon-192.png", "./icons/icon-512.png", "./icons/maskable-512.png",
  "./icons/apple-touch-icon.png", "./icons/favicon.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, {cache: "reload"})))).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil((async () => {
    const old = (await caches.keys()).filter(k => k.startsWith("film-diary-") && k !== CACHE); // only our own: the other apps share this address
    await Promise.all(old.map(k => caches.delete(k)));
    await self.clients.claim();
    // An update: show it right away in every open window instead of on the next visit
    if (old.length) for (const w of await self.clients.matchAll({type: "window"})) w.navigate(w.url).catch(() => {});
  })());
});

let weak = 0; // when a request last took too long
self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET" || !req.url.startsWith(self.registration.scope)) return; // posters come straight from TMDB
  const nav = req.mode === "navigate";
  const net = fetch(nav ? new Request(req.url, {cache: "no-cache"}) : req, nav ? undefined : {cache: "no-cache"}) // always ask GitHub if there's something newer: it lets browsers keep files for 10 minutes
    .then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
      return res;
    });
  const saved = () => caches.open(CACHE).then(c => c.match(req, {ignoreSearch: true}).then(hit => hit || (nav ? c.match("./index.html") : undefined)));
  let done = false;
  const slow = new Promise((_, no) => setTimeout(() => { if (!done) weak = Date.now(); no(new Error("slow")); }, Date.now() - weak < 30000 ? 500 : 4000)); // a very weak connection: open with the saved copy instead of waiting
  net.then(() => { done = true; weak = 0; }, () => { done = true; });
  e.respondWith(Promise.race([net, slow]).catch(async () => (await saved()) || net.catch(() => Response.error())));
  e.waitUntil(net.catch(() => {}));
});
