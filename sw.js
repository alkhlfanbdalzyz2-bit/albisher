// الشيخ بدر البشر — service worker: كاش + إشعارات
const V='bader-v4';
const VAPID_PUBLIC_KEY='BENiBr-Vjj82V_3EkspLFhIYak9ISFsW6tLkYjLEBHzEMEAl0w6fUtMogrm5MMkEC902eTjfBdBKagSNRaAkhrk';
const SHELL=['/','/index.html','/bader-albisher.jpg','/bader-arch.jpg','/mihrab.webp','/icon-192.png','/icon-512.png','/manifest.webmanifest'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL)).catch(()=>{}).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);
  if(r.method!=='GET'||u.origin!==location.origin||u.pathname.startsWith('/api/')||u.pathname.startsWith('/.netlify/'))return;
  if(r.headers.get('range'))return; // ملفات الصوت: لا كاش
  if(r.mode==='navigate'||u.pathname==='/'||u.pathname.endsWith('.html')){
    e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(V).then(x=>x.put('/index.html',c));return res}).catch(()=>caches.match('/index.html')));return;
  }
  if(/\.(mp3|m4a|aac|ogg|opus)$/i.test(u.pathname))return;
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(V).then(x=>x.put(r,c))}return res})));
});

self.addEventListener('push',event=>{
  let d={};try{d=event.data?event.data.json():{}}catch(e){d={body:event.data&&event.data.text()}}
  event.waitUntil(self.registration.showNotification(d.title||'الشيخ بدر البشر',{
    body:d.body||'',icon:'/icon-192.png',badge:'/icon-192.png',dir:'rtl',lang:'ar',tag:d.tag||'bader',data:{url:d.url||'/'}
  }));
});
self.addEventListener('notificationclick',event=>{
  event.notification.close();
  const url=new URL((event.notification.data&&event.notification.data.url)||'/',self.location.origin).href;
  event.waitUntil((async()=>{
    const all=await self.clients.matchAll({type:'window',includeUncontrolled:true});
    for(const c of all){if(new URL(c.url).origin===self.location.origin){await c.focus();try{await c.navigate(url)}catch(e){}return}}
    await self.clients.openWindow(url);
  })());
});
function b64ToU8(s){const p='='.repeat((4-s.length%4)%4);const raw=atob((s+p).replace(/-/g,'+').replace(/_/g,'/'));return Uint8Array.from(raw,ch=>ch.charCodeAt(0))}
self.addEventListener('pushsubscriptionchange',event=>{
  event.waitUntil((async()=>{
    const sub=await self.registration.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:b64ToU8(VAPID_PUBLIC_KEY)});
    await fetch('/api/push/subscribe',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({subscription:sub.toJSON()})});
  })());
});
