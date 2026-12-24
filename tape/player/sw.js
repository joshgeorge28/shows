/* Shows offline helper (Dec 8 2026): keeps today's spoken anchor audio and quiz audio on the phone so a dead zone
   doesn't stop the show. Only this site's own small mp3s are cached; official video/podcast streams are never touched. */
const C='shows-anchors-v2';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  await self.clients.claim();
  for(const k of await caches.keys())if(k!==C)await caches.delete(k);   // Dec 9 2026: drop the old cache (it held this morning's voice)
  const c=await caches.open(C),keys=await c.keys(),cut=Date.now()-9*864e5;   // drop anchors older than 9 days (weekly show)
  for(const k of keys){const m=k.url.match(/editions\/(\d{4}-\d{2}-\d{2})\//);if(m&&Date.parse(m[1])<cut)await c.delete(k)}
})()));
self.addEventListener('message',e=>{const urls=(e.data&&e.data.cache)||[];e.waitUntil((async()=>{const c=await caches.open(C);
  for(const u of urls){try{if(new URL(u).origin!==self.location.origin)continue;if(await c.match(u))continue;const r=await fetch(u);if(r.ok)await c.put(u,r)}catch(x){}}})())});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);
  if(u.origin!==self.location.origin||!/\/editions\/.+\.mp3$/.test(u.pathname))return;
  e.respondWith((async()=>{const c=await caches.open(C);let hit=await c.match(e.request.url);
    if(!hit){try{const full=await fetch(e.request.url);if(full.ok&&full.status===200){await c.put(e.request.url,full.clone());hit=full}else return full}
      catch(x){return fetch(e.request)}}
    const range=e.request.headers.get('range');
    if(!range)return hit;
    /* media players (Safari) ask for byte ranges: answer 206 from the cached file */
    const buf=await hit.arrayBuffer(),m=/bytes=(\d*)-(\d*)/.exec(range)||[];
    const a=m[1]?+m[1]:0,b=m[2]?Math.min(+m[2],buf.byteLength-1):buf.byteLength-1;
    return new Response(buf.slice(a,b+1),{status:206,statusText:'Partial Content',headers:{'Content-Type':'audio/mpeg','Content-Range':`bytes ${a}-${b}/${buf.byteLength}`,'Content-Length':String(b-a+1),'Accept-Ranges':'bytes'}})})())});
