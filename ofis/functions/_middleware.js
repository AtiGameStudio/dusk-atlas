// Nur Gecesi Paneli: şifre kapısı + API (Cloudflare Pages Functions)
// Bağlamalar: KAYIT (para-ofisi-kayit KV), SECIM (insta secim DURUM KV, ng:token / ng:fbsecret), NUR (nur-gecesi worker), gizli OFIS_SIFRE, NUR_ANAHTAR
const DURUM = 'https://raw.githubusercontent.com/AtiGameStudio/dusk-atlas/main/ofis/durum.json';
const GIRIS_URL = 'https://www.facebook.com/dialog/oauth?client_id=2607249023021787&config_id=1452237706495846&redirect_uri=https%3A%2F%2Fsecim.ascdijital.com%2Fig-giris&response_type=code';

async function ozet(s) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('ofis:' + s));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}

function giris(hata) {
  const html = `<!doctype html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Nur Gecesi Paneli</title><style>
body{margin:0;min-height:100vh;display:grid;place-items:center;background:#0b1020 radial-gradient(circle at 50% 0,#1b2547,#0b1020 70%);color:#ece7da;font:16px system-ui,"Segoe UI",sans-serif}
form{background:#121a33;padding:34px 30px;border-radius:18px;width:min(320px,86vw);box-shadow:0 20px 60px #0009;border:1px solid #232d52}
h1{margin:0 0 4px;font-size:22px;font-weight:600}h1 span{color:#e9c46a}small{display:block;color:#8a93b5;margin-bottom:20px}
input{width:100%;box-sizing:border-box;padding:13px;border-radius:10px;border:1px solid #2a3560;background:#0b1020;color:#fff;font-size:16px}
button{margin-top:12px;width:100%;padding:13px;border:0;border-radius:10px;background:#e9c46a;color:#1d1603;font-weight:700;font-size:16px;cursor:pointer}
p{color:#ff8a80;margin:10px 0 0;font-size:14px}</style></head><body>
<form method="post" action="/giris"><h1>☾ Nur <span>Gecesi</span></h1><small>Yönetim paneli</small>
<input type="password" name="sifre" placeholder="Şifre" autofocus required>
<button>Gir</button>${hata ? '<p>Şifre yanlış.</p>' : ''}</form></body></html>`;
  return new Response(html, { status: hata ? 401 : 200, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' } });
}

const J = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const kv = async (env, k, v) => JSON.parse((await env.KAYIT.get(k)) || 'null') ?? v;
const calistir = env => env.NUR?.fetch('https://nur/calis', { headers: { 'x-anahtar': env.NUR_ANAHTAR } }).then(r => r.json()).catch(() => null);

export async function onRequest({ request, env, next, waitUntil }) {
  const url = new URL(request.url), P = url.pathname;
  if (!env.OFIS_SIFRE) return new Response('Panel şifresi ayarlı değil.', { status: 503 });
  const hedef = await ozet(env.OFIS_SIFRE);

  if (P === '/giris' && request.method === 'POST') {
    const f = await request.formData();
    if ((await ozet(f.get('sifre') || '')) === hedef)
      return new Response(null, { status: 303, headers: { Location: '/', 'Set-Cookie': `ofis=${hedef}; Path=/; Max-Age=31536000; HttpOnly; Secure; SameSite=Lax` } });
    return giris(true);
  }
  const cerez = (request.headers.get('Cookie') || '').split(/;\s*/);
  if (!cerez.includes('ofis=' + hedef)) return giris(false);

  if (P === '/cikis') return new Response(null, { status: 303, headers: { Location: '/', 'Set-Cookie': 'ofis=; Path=/; Max-Age=0' } });
  if (P === '/baglan') return Response.redirect(GIRIS_URL, 302);

  if (P === '/api/panel') {
    let d = {};
    try { d = await (await fetch(DURUM + '?t=' + Date.now(), { cf: { cacheTtl: 20 } })).json(); } catch (e) {}
    const tok = JSON.parse((await env.SECIM.get('ng:token')) || 'null');
    const sira = (await kv(env, 'ng:sira', [])).map(({ k, ...g }) => g);
    return J({
      nur: d.nur || {}, guncellendi: d.guncellendi, projeler: d.projeler || [], promptlar: d.promptlar || [],
      uyarilar: await kv(env, 'uyarilar', null), cizgiAd: await kv(env, 'cizgi:ad', null),
      ytsira: (await kv(env, 'yt:sira', [])).map(({ yer, aciklama, etiketler, ...g }) => g),
      tamamlar: await kv(env, 'tamamlar', {}), yuklendi: await kv(env, 'yt:yuklendi', {}),
      sira, istat: await kv(env, 'ng:istat', null), istatAti: await kv(env, 'ati:istat', null), istatAs: await kv(env, 'as:istat', null), fb: await kv(env, 'fb:istat', null), shopier: await kv(env, 'shopier:istat', null), log: await kv(env, 'ng:log', []),
      ig: { bagli: !!tok?.token, zaman: tok?.zaman || null, sure: tok?.sure || null, anahtar: !!(await env.SECIM.get('ng:fbsecret')) },
    });
  }
  if (P === '/api/ytistat') {  // herkese açık veri: RSS (son 15 video izlenme/beğeni) + kanal sayfası (abone); 30 dk önbellek
    const K = ['cf', 'cfe', 'ng', 'en', 'da', 'dv', 'ase', 'bk'].includes(url.searchParams.get('k')) ? url.searchParams.get('k') : 'ng';
    const ck = new Request('https://ofis.ascdijital.com/_ytistat5_' + K), c = caches.default;
    const eski = await c.match(ck); if (eski) return eski;
    if (K !== 'ng') {  // EN / Dusk: sadece Google girişi (yt:oauth:<kanal>)
      let resmi = null;
      try { resmi = await ytResmi(env, 'yt:oauth:' + K); } catch (e) { resmi = { hata: String(e).slice(0, 200) }; }
      const r = J({ abone: resmi?.abone ?? null, video: resmi?.video ?? null, videolar: resmi?.videolar || [], resmi, zaman: new Date().toISOString() });
      r.headers.set('Cache-Control', 'max-age=900'); waitUntil(c.put(ck, r.clone()));
      return r;
    }
    const KANAL = 'UC6__7RNlLk1NIhdbw56D6pg', UA = { 'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'en' };
    const [rss, sayfa] = await Promise.all([fetch('https://www.youtube.com/feeds/videos.xml?channel_id=' + KANAL).then(r => r.text()).catch(() => ''),
      fetch('https://www.youtube.com/channel/' + KANAL, { headers: UA }).then(r => r.text()).catch(() => '')]);
    const al = (s, re) => (s.match(re) || [])[1];
    const videolar = rss.split('<entry>').slice(1).map(e => ({ id: al(e, /<yt:videoId>([^<]+)/), baslik: al(e, /<title>([^<]*)/)?.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'"),
      tarih: al(e, /<published>([^<]+)/), izlenme: +al(e, /views="(\d+)"/) || 0, begeni: +al(e, /starRating count="(\d+)"/) || 0 }));
    // RSS en fazla 15 video verir: görülen her videonun son sayısı KV'de birikir, eskiler de toplamda kalır
    const birikim = await kv(env, 'yt:videolar', {});
    for (const v of videolar) if (v.id) birikim[v.id] = v;
    if (videolar.length) waitUntil(env.KAYIT.put('yt:videolar', JSON.stringify(birikim)));
    videolar.splice(0, videolar.length, ...Object.values(birikim).sort((a, b) => b.tarih.localeCompare(a.tarih)));
    const ab = al(sayfa, /([\d.,]+[KMB]?) subscribers?\b/);
    const abone = ab ? Math.round(parseFloat(ab.replace(',', '')) * ({ K: 1e3, M: 1e6, B: 1e9 }[ab.slice(-1)] || 1)) : null;
    const vs = al(sayfa, /([\d,]+) videos/);
    let resmi = null;  // Google girişi (yt:oauth) varsa: gerçek abone, tüm videolar, izlenme saati (Analytics)
    try { resmi = await ytResmi(env); } catch (e) { resmi = { hata: String(e).slice(0, 200) }; }
    const r = J({ abone: resmi?.abone ?? abone, video: resmi?.video ?? (vs ? +vs.replace(/,/g, '') : null),
      videolar: resmi?.videolar?.length ? resmi.videolar : videolar, resmi, zaman: new Date().toISOString() });
    r.headers.set('Cache-Control', 'max-age=900'); waitUntil(c.put(ck, r.clone()));
    return r;
  }
  if (request.method === 'POST' && P.startsWith('/api/')) {
    const b = await request.json().catch(() => ({}));
    if (P === '/api/tamam') {
      const t = await kv(env, 'tamamlar', {});
      t[String(b.id).slice(0, 80)] = { zaman: new Date().toISOString(), ne: String(b.ne || '').slice(0, 200), cevap: b.cevap ? String(b.cevap).slice(0, 200) : null };
      await env.KAYIT.put('tamamlar', JSON.stringify(t));
      return J({ ok: true });
    }
    if (P === '/api/yt') {
      const y = await kv(env, 'yt:yuklendi', {});
      y[String(b.id).slice(0, 80)] = !!b.yuklendi;
      await env.KAYIT.put('yt:yuklendi', JSON.stringify(y));
      return J({ ok: true });
    }
    if (P === '/api/anahtar') {
      const s = String(b.anahtar || '').trim();
      if (!/^[0-9a-f]{32}$/i.test(s)) return J({ hata: 'Anahtar 32 karakterlik harf/rakam olmalı. Tekrar kopyala.' }, 400);
      await env.SECIM.put('ng:fbsecret', s);
      return J({ ok: true, git: '/baglan' });
    }
    if (P === '/api/yt/kapak') {  // kanal doğrulandıktan sonra: kapağı konamamış videolarda kapağı yeniden dene
      const s = await kv(env, 'yt:sira', []); let n = 0;
      for (const g of s) if (g.kapak_bekliyor && g.video && g.kapak) { g.durum = 'kapak'; delete g.kapak_bekliyor; delete g.uyari; delete g.hata; n++; }
      await env.KAYIT.put('yt:sira', JSON.stringify(s));
      if (n) waitUntil(calistir(env));
      return J({ ok: true, n });
    }
    const s = await kv(env, 'ng:sira', []), g = s.find(x => x.id === b.id);
    if (!g) return J({ hata: 'gönderi yok' }, 404);
    if (P === '/api/ig/simdi') { g.zaman = new Date().toISOString(); g.durum = 'bekliyor'; delete g.hata; }
    else if (P === '/api/ig/tekrar') { g.durum = 'bekliyor'; delete g.hata; delete g.kap; }
    else if (P === '/api/ig/sil') {
      for (const d of [...(g.dosyalar || []), g.kapak].filter(Boolean)) await env.KAYIT.delete('m:' + d);
      s.splice(s.indexOf(g), 1);
    } else return J({ hata: 'bilinmeyen' }, 400);
    await env.KAYIT.put('ng:sira', JSON.stringify(s));
    if (P !== '/api/ig/sil') waitUntil(calistir(env));
    return J({ ok: true });
  }
  if (P.startsWith('/api/medya/')) {
    const m = await env.KAYIT.getWithMetadata('m:' + decodeURIComponent(P.slice(11)), 'stream');
    if (!m.value) return new Response('yok', { status: 404 });
    return new Response(m.value, { headers: { 'content-type': m.metadata?.tip || 'application/octet-stream', 'cache-control': 'private, max-age=3600' } });
  }

  const res = await next();
  const h = new Headers(res.headers);
  h.set('cache-control', 'no-store');
  h.set('x-robots-tag', 'noindex');
  return new Response(res.body, { status: res.status, headers: h });
}

async function ytResmi(env, anahtar = 'yt:oauth') {
  const o = await kv(env, anahtar, null); if (!o) return null;
  const t = await fetch('https://oauth2.googleapis.com/token', { method: 'POST', body: new URLSearchParams({ client_id: o.client_id, client_secret: o.client_secret, refresh_token: o.refresh_token, grant_type: 'refresh_token' }) }).then(r => r.json());
  if (!t.access_token) return { hata: 'token: ' + (t.error || '?') };
  const g = u => fetch(u, { headers: { Authorization: 'Bearer ' + t.access_token } }).then(r => r.json());
  const ch = (await g('https://www.googleapis.com/youtube/v3/channels?part=statistics,contentDetails&mine=true')).items?.[0];
  if (!ch) return { hata: 'kanal yok' };
  const ids = []; let sayfa = '';
  for (let i = 0; i < 6; i++) {
    const pl = await g(`https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults=50&playlistId=${ch.contentDetails.relatedPlaylists.uploads}${sayfa ? '&pageToken=' + sayfa : ''}`);
    ids.push(...(pl.items || []).map(x => x.contentDetails.videoId)); if (!(sayfa = pl.nextPageToken)) break;
  }
  const bug = new Date(Date.now() + 3 * 36e5).toISOString().slice(0, 10), yil = new Date(Date.now() - 365 * 864e5).toISOString().slice(0, 10);
  const A = q => g(`https://youtubeanalytics.googleapis.com/v2/reports?ids=channel==MINE&startDate=${yil}&endDate=${bug}&${q}`);
  const [top, vid] = await Promise.all([A('metrics=views,estimatedMinutesWatched,subscribersGained,subscribersLost,likes'),
    A('dimensions=video&metrics=views,estimatedMinutesWatched,averageViewPercentage,likes&sort=-views&maxResults=200')]);
  const an = {}; for (const r of vid.rows || []) an[r[0]] = { dakika: r[2], yuzde: r[3] };
  const videolar = [];
  for (let i = 0; i < ids.length; i += 50) {
    const v = await g('https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics,contentDetails,status&id=' + ids.slice(i, i + 50).join(','));
    for (const x of v.items || []) videolar.push({ id: x.id, baslik: x.snippet.title, tarih: x.status.publishAt || x.snippet.publishedAt, durum: x.status.privacyStatus,
      planli: x.status.privacyStatus === 'private' && !!x.status.publishAt, sure: x.contentDetails.duration,
      izlenme: +x.statistics.viewCount || 0, begeni: +x.statistics.likeCount || 0, yorum: +x.statistics.commentCount || 0, ...an[x.id] });
  }
  videolar.sort((a, b) => b.tarih.localeCompare(a.tarih));
  const tr = top.rows?.[0] || [];
  return { abone: +ch.statistics.subscriberCount, video: +ch.statistics.videoCount, toplamIzlenme: +ch.statistics.viewCount, videolar,
    yil: { izlenme: tr[0] || 0, saat: Math.round((tr[1] || 0) / 6) / 10, aboneKazanc: tr[2] || 0, aboneKayip: tr[3] || 0, begeni: tr[4] || 0 },
    hataA: top.error?.message };
}
