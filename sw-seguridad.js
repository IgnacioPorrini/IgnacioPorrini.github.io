// Service worker de Revisión de seguridad: guarda la app para usarla sin conexión.
const CACHE = "seguridad-v2";
const SHELL = [
  "/js/opinar.js",
  "/revision-seguridad.html",
  "/revision-seguridad.html?fuente=app",
  "/apps/seguridad/manifest.webmanifest",
  "/apps/seguridad/icon-192.png",
  "/apps/seguridad/icon-512.png",
  "/favicon.ico",
  "/js/volver.js",
  "/js/instalar.js"
];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("seguridad-") && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  // La página: primero la red (para recibir correcciones), si no hay conexión, la copia guardada.
  if (req.mode === "navigate") {
    e.respondWith(fetch(req).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return r; })
      .catch(() => caches.match(req, {ignoreSearch: true}).then(r => r || caches.match("/revision-seguridad.html"))));
    return;
  }
  // Tipografías e íconos: la copia guardada y, en segundo plano, se actualiza.
  if (url.origin === location.origin || url.host.endsWith("fonts.googleapis.com") || url.host.endsWith("fonts.gstatic.com")) {
    e.respondWith(caches.open(CACHE).then(c => c.match(req).then(hit => {
      const net = fetch(req).then(r => { if (r.ok || r.type === "opaque") c.put(req, r.clone()); return r; }).catch(() => hit);
      return hit || net;
    })));
  }
});
