// The Long Game: keeps a copy of the tracker on the phone so it opens with no signal.
// Always fetches the newest version from the internet first, skipping any saved copy, so updates show straight away.
const CACHE='long-game-v67';
const FILES=['./','./index.html','./adam/','./adam/index.html','./adam/manifest.webmanifest','./manifest.webmanifest','./icon-192.png','./icon-512.png','./apple-touch-icon.png','./print.html'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
 const page=r.mode==='navigate'||/\/(index\.html)?$/.test(new URL(r.url).pathname);
 e.respondWith(fetch(r,{cache:page?'no-store':'no-cache'}).then(res=>{if(res.ok&&!new URL(r.url).search){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}return res})
  .catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match('./index.html'))))});
