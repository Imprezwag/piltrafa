// Service worker de Piltrafa: guarda el sitio para usarlo sin internet.
// Páginas: primero la red (así se ven los cambios), si no hay conexión, lo guardado.
// Fuentes, íconos y estilos: lo guardado primero. PDF: se guardan recién cuando alguien los abre.
const VERSION = "piltrafa-__VERSION__";
const ARCHIVOS = __ARCHIVOS__;

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(ARCHIVOS.map(u => new Request(u, { cache: "reload" })))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("piltrafa-") && k !== VERSION && k !== "piltrafa-pdf")
    .map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const r = e.request;
  if (r.method !== "GET" || new URL(r.url).origin !== location.origin) return;
  const url = new URL(r.url);
  if (url.pathname.endsWith(".pdf")) {
    e.respondWith(caches.open("piltrafa-pdf").then(c => fetch(r).then(res => { if (res.ok) c.put(r, res.clone()); return res; })
      .catch(() => c.match(r))));
    return;
  }
  if (r.mode === "navigate") {
    e.respondWith(fetch(r).then(res => { const copia = res.clone(); caches.open(VERSION).then(c => c.put(r, copia)); return res; })
      .catch(() => caches.match(r, { ignoreSearch: true }).then(m => m || caches.match("./"))));
    return;
  }
  e.respondWith(caches.match(r).then(m => m || fetch(r)));
});
