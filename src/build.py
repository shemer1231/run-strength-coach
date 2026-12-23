"""Builds the standalone iPhone web app (../docs) from index.html, the single source."""
import shutil,os,json,hashlib
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));S=H+'/index.html';O=os.path.dirname(H)+'/docs';U=O+'/updates.json';keep=open(U).read() if os.path.exists(U) else None;shutil.rmtree(O,ignore_errors=True);os.makedirs(O+'/fonts')
s=open(S).read();css=''
for f,ws in(('karantina',[700]),('assistant',[400,600,700])):
    for w in ws:
        for sub,rg in(('hebrew','U+0307-0308,U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F'),('latin','U+0000-00FF,U+2000-206F,U+2190-2193,U+2212')):
            n=f'{f}-{sub}-{w}-normal.woff2';shutil.copy(f'{H}/fonts/{n}',O+'/fonts/'+n)
            css+=f"@font-face{{font-family:{f.title()};font-weight:{w};font-display:swap;src:url(fonts/{n}) format('woff2');unicode-range:{rg}}}\n"
open(O+'/fonts.css','w').write(css)
i=s.index('<link rel="stylesheet" href="https://fonts');j=s.index('>',i)+1
s=s[:i]+'''<link rel="stylesheet" href="fonts.css"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
<meta name="theme-color" content="#b93a25"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="robots" content="noindex">'''+s[j:]
s=s.replace('<html lang="he" dir="rtl">','<html lang="he" dir="rtl" data-app="1">').replace('</body></html>',"<script>if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{})</script></body></html>")
open(O+'/index.html','w').write(s)
json.dump({'name':'מאמן ריצה וכוח','short_name':'מאמן כושר','lang':'he','dir':'rtl','start_url':'./','scope':'./','display':'standalone','background_color':'#b93a25','theme_color':'#b93a25','icons':[{'src':f'icon-{n}.png','sizes':f'{n}x{n}','type':'image/png'} for n in(192,512)]},open(O+'/manifest.webmanifest','w'),ensure_ascii=False)
# research proposals are written by the monthly check: never overwrite them
if keep:open(U,'w').write(keep)
else:json.dump({'check':{'date':'23.12.2026','note':''},'updates':[]},open(O+'/updates.json','w'),ensure_ascii=False)
open(O+'/.nojekyll','w').close()
files=['./','fonts.css','manifest.webmanifest','updates.json','icon-180.png','icon-192.png','icon-512.png']+sorted('fonts/'+x for x in os.listdir(O+'/fonts'))
open(O+'/sw.js','w').write(f"const V='{hashlib.md5(s.encode()).hexdigest()[:8]}',F={json.dumps(files)};\n"+"""self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
// network first, so edits arrive on the next open; saved copy when offline
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const c=r.clone();e.waitUntil(caches.open(V).then(x=>x.put(e.request,c)))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('./'))))});
""")
svg='''<body style="margin:0"><svg width="100%" height="100%" viewBox="0 0 512 512" style="display:block"><rect width="512" height="512" fill="#b93a25"/><path d="M-20 512V420Q256 90 532 420V512Z" fill="#6f1d10"/><g fill="none" stroke="#fff" stroke-width="15"><path d="M-20 340Q256 10 532 340"/><path d="M-20 420Q256 90 532 420"/><path d="M-20 260Q256 -70 532 260"/></g><circle cx="256" cy="215" r="52" fill="#ffe14a"/></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for n in(180,192,512):
        g=b.new_page(viewport={'width':n,'height':n});g.set_content('<!DOCTYPE html>'+svg);g.screenshot(path=f'{O}/icon-{n}.png')

# keep the Xcode project's web copy in step (no service worker inside a native shell)
W=os.path.dirname(H)+'/iphone/www';shutil.rmtree(W,ignore_errors=True);shutil.copytree(O,W,ignore=shutil.ignore_patterns('sw.js','.nojekyll'))
t=open(W+'/index.html').read();k=t.index("<script>if('serviceWorker'");open(W+'/index.html','w').write(t[:k]+t[t.index('</script>',k)+9:])
