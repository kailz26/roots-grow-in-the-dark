// Kill-switch service worker.
//
// v48 shipped a caching service worker that interacted badly with the live
// site, causing ERR_FAILED for visitors whose browsers had installed it.
// This replacement does three things:
//   1. Takes over immediately (skipWaiting + clients.claim).
//   2. Deletes EVERY cache on activate, so nothing stale survives.
//   3. Unregisters itself, so the next page load has no SW interfering.
//
// PWA install (add to home screen) still works without a service worker on
// most browsers — the manifest.json is what actually controls installability.
// We may add a more careful SW back later, but only after real testing.

self.addEventListener('install', function(event){
  self.skipWaiting();
});

self.addEventListener('activate', function(event){
  event.waitUntil((async function(){
    try {
      var names = await caches.keys();
      await Promise.all(names.map(function(n){ return caches.delete(n); }));
    } catch (e) {}
    try {
      await self.clients.claim();
    } catch (e) {}
    try {
      await self.registration.unregister();
    } catch (e) {}
    try {
      var clients = await self.clients.matchAll({ type: 'window' });
      clients.forEach(function(client){
        try { client.navigate(client.url); } catch (e) {}
      });
    } catch (e) {}
  })());
});

// Pass every fetch through to the network. No interception, no caching.
self.addEventListener('fetch', function(event){
  // intentionally no event.respondWith — browser handles it natively
});
