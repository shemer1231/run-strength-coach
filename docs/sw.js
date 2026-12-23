const V='90a324c1',F=["./", "fonts.css", "manifest.webmanifest", "updates.json", "icon-180.png", "icon-192.png", "icon-512.png", "fonts/assistant-hebrew-400-normal.woff2", "fonts/assistant-hebrew-600-normal.woff2", "fonts/assistant-hebrew-700-normal.woff2", "fonts/assistant-latin-400-normal.woff2", "fonts/assistant-latin-600-normal.woff2", "fonts/assistant-latin-700-normal.woff2", "fonts/karantina-hebrew-700-normal.woff2", "fonts/karantina-latin-700-normal.woff2"];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
// network first, so edits arrive on the next open; saved copy when offline
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const c=r.clone();e.waitUntil(caches.open(V).then(x=>x.put(e.request,c)))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('./'))))});
