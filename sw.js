/* Service worker do app instalado (só na versão publicada em HTTPS; o arquivo baixado não usa).
   Estratégia "rede primeiro": com internet, abre sempre a versão mais nova (o navegador só baixa de novo se o
   arquivo mudou); sem internet, abre a última versão guardada. Nada além dos arquivos do próprio app é guardado. */
"use strict";
var VERSAO = "93c3a6c516";
var CACHE = "manual-" + VERSAO;
var ARQUIVOS = ["./index.html", "./manifest.webmanifest", "./icone-192.png", "./icone-512.png", "./icone-mascara-512.png"];

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(ARQUIVOS); }).then(function () {
    return self.skipWaiting();
  }));
});

self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (nomes) {
    return Promise.all(nomes.filter(function (n) { return n.indexOf("manual-") === 0 && n !== CACHE; })
      .map(function (n) { return caches.delete(n); }));
  }).then(function () { return self.clients.claim(); }));
});

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== self.location.origin) return;  // links externos: normal
  var pagina = req.mode === "navigate";
  var chave = pagina ? "./index.html" : req;
  e.respondWith(
    fetch(pagina ? new Request("./index.html", { cache: "no-cache" }) : new Request(req, { cache: "no-cache" }))
      .then(function (resp) {
        if (resp && resp.ok) {
          var copia = resp.clone();
          caches.open(CACHE).then(function (c) { c.put(chave, copia); });
        }
        return resp;
      })
      .catch(function () {
        return caches.match(chave, { ignoreSearch: true }).then(function (r) {
          return r || caches.match("./index.html");
        });
      })
  );
});
