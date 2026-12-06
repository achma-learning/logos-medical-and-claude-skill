/* Service worker : met tout le site en cache à la première visite (mode hors ligne).
   VERSION est remplacée à chaque construction ; changer le contenu = nouveau cache. */
const VERSION = "__VERSION__";
const FILES = __FILES__;

self.addEventListener("install", (e) => {
  e.waitUntil((async () => {
    const c = await caches.open(VERSION);
    await Promise.all(FILES.map((u) => c.add(u).catch(() => {})));
    self.skipWaiting();
  })());
});

self.addEventListener("activate", (e) => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k !== VERSION) await caches.delete(k);
    await self.clients.claim();
  })());
});

self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  e.respondWith((async () => {
    const hit = await caches.match(e.request, { ignoreSearch: true });
    if (hit) return hit;
    try {
      const res = await fetch(e.request);
      const c = await caches.open(VERSION);
      c.put(e.request, res.clone());
      return res;
    } catch (err) {
      return (await caches.match("index.html")) || Response.error();
    }
  })());
});
