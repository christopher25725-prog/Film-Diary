// Film Diary offline helper: keeps a copy of the app and its data so it opens without internet.
// Network first, so a new version or a new film on GitHub is picked up whenever you're online.
const CACHE = "film-diary-shell-v3";
const FILES = ["./", "./index.html", "./manifest.webmanifest",
  "./entries.json", "./new.json", "./lists.json", "./watchlist.json", "./rated.json", "./sync.json",
  "./icons/icon-192.png", "./icons/icon-512.png", "./icons/maskable-512.png",
  "./icons/apple-touch-icon.png", "./icons/favicon.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith("film-diary-") && k !== CACHE) /* only our own: the other apps share this address */.map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET" || !req.url.startsWith(self.registration.scope)) return; // posters come straight from TMDB
  e.respondWith(
    fetch(req)
      .then(res => {
        if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
        return res;
      })
      .catch(() => caches.open(CACHE).then(c => c.match(req, {ignoreSearch: true})
        .then(hit => hit || (req.mode === "navigate" ? c.match("./index.html") : Response.error()))))
  );
});
