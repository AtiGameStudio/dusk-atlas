// Para Ofisi: şifre kapısı + küçük vekil uçlar (Cloudflare Pages Functions)
const DURUM = 'https://raw.githubusercontent.com/AtiGameStudio/dusk-atlas/main/ofis/durum.json';

async function ozet(s) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('ofis:' + s));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}

function giris(hata) {
  const html = `<!doctype html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Para Ofisi</title><style>
body{margin:0;min-height:100vh;display:grid;place-items:center;background:#0e1220;color:#e8e6f0;font:16px system-ui,sans-serif}
form{background:#161b2e;padding:32px;border-radius:14px;width:min(320px,86vw);box-shadow:0 10px 40px #0008}
h1{margin:0 0 18px;font-size:20px;letter-spacing:.04em}h1 span{color:#ffb347}
input{width:100%;box-sizing:border-box;padding:12px;border-radius:8px;border:1px solid #2a3150;background:#0e1220;color:#fff;font-size:16px}
button{margin-top:12px;width:100%;padding:12px;border:0;border-radius:8px;background:#ffb347;color:#1a1300;font-weight:700;font-size:16px;cursor:pointer}
p{color:#ff6b6b;margin:10px 0 0;font-size:14px}</style></head><body>
<form method="post" action="/giris"><h1>PARA <span>OFİSİ</span></h1>
<input type="password" name="sifre" placeholder="Şifre" autofocus required>
<button>Gir</button>${hata ? '<p>Şifre yanlış.</p>' : ''}</form></body></html>`;
  return new Response(html, { status: hata ? 401 : 200, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' } });
}

export async function onRequest({ request, env, next }) {
  const url = new URL(request.url);
  if (!env.OFIS_SIFRE) return new Response('Ofis şifresi ayarlı değil.', { status: 503 });
  const hedef = await ozet(env.OFIS_SIFRE);

  if (url.pathname === '/giris' && request.method === 'POST') {
    const f = await request.formData();
    if ((await ozet(f.get('sifre') || '')) === hedef) {
      return new Response(null, { status: 303, headers: {
        Location: '/', 'Set-Cookie': `ofis=${hedef}; Path=/; Max-Age=31536000; HttpOnly; Secure; SameSite=Lax` } });
    }
    return giris(true);
  }

  const cerez = (request.headers.get('Cookie') || '').split(/;\s*/);
  if (!cerez.includes('ofis=' + hedef)) return giris(false);

  if (url.pathname === '/cikis') {
    return new Response(null, { status: 303, headers: { Location: '/', 'Set-Cookie': 'ofis=; Path=/; Max-Age=0' } });
  }
  if (url.pathname === '/api/durum') {
    let d;
    try { d = await (await fetch(DURUM + '?t=' + Date.now(), { cf: { cacheTtl: 20 } })).json(); }
    catch (e) { d = await (await env.ASSETS.fetch(new Request(url.origin + '/durum-yerel.json'))).json(); } // yalnız yerel test
    d._tamamlar = env.KAYIT ? JSON.parse((await env.KAYIT.get('tamamlar')) || '{}') : {};
    return new Response(JSON.stringify(d), { headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
  }
  if (url.pathname === '/api/tamam' && request.method === 'POST') {
    if (!env.KAYIT) return new Response('kayit yok', { status: 501 });
    const { id, ne, cevap } = await request.json();
    const t = JSON.parse((await env.KAYIT.get('tamamlar')) || '{}');
    t[String(id).slice(0, 80)] = { zaman: new Date().toISOString(), ne: String(ne || '').slice(0, 200), cevap: cevap ? String(cevap).slice(0, 200) : null };
    await env.KAYIT.put('tamamlar', JSON.stringify(t));
    return new Response('ok');
  }
  if (url.pathname === '/api/txt') {
    const u = url.searchParams.get('u') || '';
    if (!u.startsWith('https://github.com/AtiGameStudio/')) return new Response('izin yok', { status: 400 });
    const r = await fetch(u, { cf: { cacheTtl: 300 } });
    return new Response(await r.text(), { status: r.status, headers: { 'content-type': 'text/plain; charset=utf-8' } });
  }

  const res = await next();
  const h = new Headers(res.headers);
  h.set('cache-control', 'no-store');
  h.set('x-robots-tag', 'noindex');
  return new Response(res.body, { status: res.status, headers: h });
}
