// Nur Gecesi Instagram yayıncısı (Cloudflare Worker, cron 5 dk).
// KV KAYIT (para-ofisi-kayit): ng:sira (gönderi kuyruğu), ng:istat (hesap istatistiği), ng:log, m:<ad> (geçici medya dosyası, metadata {k,tip}).
// KV SECIM (insta secim DURUM): ng:token (secim.ascdijital.com/ig-giris yazar).
// Medya Instagram'a /m/<ad>?k=<anahtar> adresinden verilir; yayından sonra silinir.

import { ytCalis } from './yt.js';
import { bekci } from './bekci.js';

const G = 'https://graph.facebook.com/v27.0';
const IG = '17841459733142856';
// ikinci hesap: @atigamestudio (Asecko Studio videoları). Kuyruk kaydında hesap:'ati'; anahtar aynı ng:token; Facebook'a kopyalanmaz.
const HESAP = { ng: { id: IG, istat: 'ng:istat' }, ati: { id: '17841477706975152', istat: 'ati:istat' }, as: { id: '17841480865013963', istat: 'as:istat' } };  // as = @anneyim.soruyorum
const hsp = g => HESAP[g?.hesap] ? g.hesap : 'ng';
const KOK = 'https://nur-gecesi.asckoala.workers.dev';

async function token(env, h = 'ng') {
  // iki hesap aynı portföyde: tek giriş (SECIM ng:token) ikisini de kapsar, h ayrımı gerekmiyor
  const t = JSON.parse((await env.SECIM.get('ng:token')) || 'null');
  return t?.token || null;
}

async function api(env, yol, params = {}, method = 'GET', h = 'ng') {
  const tok = await token(env, h);
  if (!tok) return { error: { message: 'Instagram bağlı değil (token yok)' } };
  const q = new URLSearchParams({ ...params, access_token: tok });
  const r = method === 'GET' ? await fetch(`${G}${yol}?${q}`) : await fetch(`${G}${yol}`, { method, body: q });
  return r.json().catch(() => ({ error: { message: 'HTTP ' + r.status } }));
}

const sira = async env => JSON.parse((await env.KAYIT.get('ng:sira')) || '[]');
const medyaUrl = (g, ad) => /^https:/.test(ad) ? ad : `${KOK}/m/${encodeURIComponent(ad)}?k=${g.k}`;

async function log(env, s) {
  const l = JSON.parse((await env.KAYIT.get('ng:log')) || '[]');
  l.unshift({ t: Date.now(), s }); await env.KAYIT.put('ng:log', JSON.stringify(l.slice(0, 40)));
}

// Bir gönderiyi bir adım ilerlet. Dönüş: değişti mi.
async function ilerlet(env, g) {
  const now = Date.now(), hs = hsp(g), IGH = HESAP[hs].id, ap = (yol, p, m) => api(env, yol, p, m, hs);
  if (g.durum === 'bekliyor' && Date.parse(g.zaman) <= now && g.kanal === 'fb') {  // sadece Facebook sayfası (IG'ye gitmez)
    g.fb = await fbPaylas(env, g).catch(e => ({ hata: String(e.message || e) }));
    if (g.fb.id) { Object.assign(g, { durum: 'yayinda', yayin: now, link: 'https://www.facebook.com/' + g.fb.id, silZaman: now + 3 * 3600e3 }); await log(env, `${g.baslik}: Facebook (yalnız FB) yayında`); }
    else { g.durum = 'hata'; g.hata = 'FB: ' + g.fb.hata; await log(env, `${g.baslik}: ${g.hata}`); }
    return true;
  }
  if (g.durum === 'bekliyor' && Date.parse(g.zaman) <= now) {
    let k;
    const tur = g.tur;
    if (tur === 'reels') {
      const p = { media_type: 'REELS', video_url: medyaUrl(g, g.dosyalar[0]), caption: g.metin || '', share_to_feed: 'true' };
      if (g.kapak) p.cover_url = medyaUrl(g, g.kapak);
      k = await ap(`/${IGH}/media`, p, 'POST');
    } else if (tur === 'gorsel') {
      k = await ap(`/${IGH}/media`, { image_url: medyaUrl(g, g.dosyalar[0]), caption: g.metin || '' }, 'POST');
    } else if (tur === 'kaydirmali') {
      // sayfalar: jpg/png → IMAGE, mp4 → VIDEO (müzikli). Videolar işlenince karusel kurulur (durum 'cocuk').
      g.cocuklar = [];
      for (const d of g.dosyalar) {
        const v = /\.mp4$/i.test(d);
        const c = await ap(`/${IGH}/media`, v ? { media_type: 'VIDEO', video_url: medyaUrl(g, d), is_carousel_item: 'true' } : { image_url: medyaUrl(g, d), is_carousel_item: 'true' }, 'POST');
        if (!c.id) { k = c; break; }
        g.cocuklar.push(c.id);
      }
      if (!k) { g.durum = 'cocuk'; g.bas = now; return true; }
    } else if (tur === 'hikaye') {
      const d = g.dosyalar[0], v = /\.mp4$/i.test(d);
      k = await ap(`/${IGH}/media`, { media_type: 'STORIES', [v ? 'video_url' : 'image_url']: medyaUrl(g, d) }, 'POST');
    }
    if (k?.id) {
      g.kap = k.id; g.durum = 'isleniyor'; g.bas = now;
      for (let i = 0; i < 8; i++) { await new Promise(r => setTimeout(r, 5000)); const s = await ap(`/${g.kap}`, { fields: 'status_code' }); if (s.status_code !== 'IN_PROGRESS') break; }
      await ilerlet(env, g);
    }
    else { g.durum = 'hata'; g.hata = k?.error?.message || 'bilinmeyen hata'; await log(env, `${g.baslik}: ${g.hata}`); }
    return true;
  }
  if (g.durum === 'cocuk') {
    let hazir = true;
    for (const c of g.cocuklar) {
      const st = await ap(`/${c}`, { fields: 'status_code' });
      if (st.status_code === 'ERROR') { g.durum = 'hata'; g.hata = 'sayfa işlenemedi'; await log(env, `${g.baslik}: ${g.hata}`); return true; }
      if (st.status_code && st.status_code !== 'FINISHED') hazir = false;
    }
    if (!hazir) { if (now - g.bas > 3600e3) { g.durum = 'hata'; g.hata = 'sayfalar zaman aşımı'; return true; } return false; }
    const k = await ap(`/${IGH}/media`, { media_type: 'CAROUSEL', children: g.cocuklar.join(','), caption: g.metin || '' }, 'POST');
    if (!k.id) { g.durum = 'hata'; g.hata = k.error?.message || 'karusel hatası'; await log(env, `${g.baslik}: ${g.hata}`); return true; }
    g.kap = k.id; g.durum = 'isleniyor'; g.bas = now; return true;
  }
  if (g.durum === 'isleniyor') {
    const s = await ap(`/${g.kap}`, { fields: 'status_code,status' });
    if (s.status_code === 'FINISHED') {
      const y = await ap(`/${IGH}/media_publish`, { creation_id: g.kap }, 'POST');
      if (y.id) {
        const p = await ap(`/${y.id}`, { fields: 'permalink' });
        Object.assign(g, { durum: 'yayinda', medya: y.id, link: p.permalink || null, yayin: Date.now() });
        await log(env, `${g.baslik}: yayında`);
        // hikâye botu (insta-secim) 'devam', 'merak' gibi yorumlara dizi bağlantısı yollar: bu video dizinin değil, 'rk' kaydı botu susturur
        if (hs !== 'ng') await env.SECIM.put('rk:' + y.id, hs === 'as' ? 'anneyim' : 'asecko').catch(() => {});
        // Facebook sayfasına da paylaş (hata IG akışını bozmaz). Medya Facebook çekebilsin diye 3 saat sonra silinir.
        if (hs === 'ng' && g.tur !== 'hikaye' && !g.fb) { g.fb = await fbPaylas(env, g).catch(e => ({ hata: String(e.message || e) })); await log(env, `${g.baslik}: Facebook ${g.fb.id ? 'yayında' : 'hata: ' + g.fb.hata}`); }
        g.silZaman = Date.now() + 3 * 3600e3;
      } else { g.durum = 'hata'; g.hata = y.error?.message || 'yayın hatası'; await log(env, `${g.baslik}: ${g.hata}`); }
      return true;
    }
    if (s.status_code === 'ERROR' || now - g.bas > 3600e3) {
      g.durum = 'hata'; g.hata = s.status || s.error?.message || 'işleme zaman aşımı'; await log(env, `${g.baslik}: ${g.hata}`);
      return true;
    }
  }
  return false;
}

// ---- Facebook sayfası (KAYIT fb:sayfa = {id, token} süresiz sayfa anahtarı) ----
async function fbSayfa(env) { return JSON.parse((await env.KAYIT.get('fb:sayfa')) || 'null'); }
async function fb(env, yol, params = {}, method = 'GET') {
  const s = await fbSayfa(env); if (!s) return { error: { message: 'Facebook bağlı değil' } };
  const q = new URLSearchParams({ ...params, access_token: s.token });
  const r = method === 'GET' ? await fetch(`${G}${yol}?${q}`) : await fetch(`${G}${yol}`, { method, body: q });
  return r.json().catch(() => ({ error: { message: 'HTTP ' + r.status } }));
}

async function fbPaylas(env, g) {
  const s = await fbSayfa(env); if (!s) return { hata: 'Facebook bağlı değil' };
  const metin = g.metin || '';
  const videolar = g.dosyalar.filter(d => /\.mp4$/i.test(d)), resimler = g.dosyalar.filter(d => !/\.mp4$/i.test(d));
  if (g.tur === 'reels' || (g.tur === 'kaydirmali' && !resimler.length && videolar.length)) {
    const b = await fb(env, `/${s.id}/video_reels`, { upload_phase: 'start' }, 'POST');
    if (!b.video_id) return { hata: b.error?.message || 'reels başlatılamadı' };
    const u = await fetch(`https://rupload.facebook.com/video-upload/v27.0/${b.video_id}`, { method: 'POST', headers: { Authorization: 'OAuth ' + s.token, file_url: medyaUrl(g, videolar[0]) } });
    const uj = await u.json().catch(() => ({}));
    if (!uj.success) return { hata: uj.debug_info?.message || uj.error?.message || 'reels yüklenemedi' };
    const f = await fb(env, `/${s.id}/video_reels`, { upload_phase: 'finish', video_id: b.video_id, video_state: 'PUBLISHED', description: metin }, 'POST');
    return f.success ? { id: b.video_id, tur: 'reels' } : { hata: f.error?.message || 'reels bitirilemedi' };
  }
  if (resimler.length === 1) {
    const p = await fb(env, `/${s.id}/photos`, { url: medyaUrl(g, resimler[0]), message: metin }, 'POST');
    return p.id ? { id: p.post_id || p.id, tur: 'foto' } : { hata: p.error?.message || 'foto hatası' };
  }
  if (resimler.length > 1) {
    const ek = [];
    for (const d of resimler.slice(0, 10)) {
      const p = await fb(env, `/${s.id}/photos`, { url: medyaUrl(g, d), published: 'false' }, 'POST');
      if (!p.id) return { hata: p.error?.message || 'foto hatası' };
      ek.push({ media_fbid: p.id });
    }
    const q = { message: metin }; ek.forEach((x, i) => q[`attached_media[${i}]`] = JSON.stringify(x));
    const f = await fb(env, `/${s.id}/feed`, q, 'POST');
    return f.id ? { id: f.id, tur: 'albüm' } : { hata: f.error?.message || 'gönderi hatası' };
  }
  return { hata: 'paylaşılacak dosya yok' };
}

async function fbIstat(env) {
  const s = await fbSayfa(env); if (!s) return null;
  const h = await fb(env, `/${s.id}`, { fields: 'name,link,followers_count,fan_count,picture{url}' });
  if (h.error) return { hata: h.error.message };
  const p = await fb(env, `/${s.id}/published_posts`, { fields: 'id,message,created_time,permalink_url,full_picture,shares,reactions.summary(total_count).limit(0),comments.summary(total_count).limit(0)', limit: '25' });
  const gonderi = (p.data || []).map(x => ({ id: x.id, metin: (x.message || '').split('\n')[0].slice(0, 90), zaman: x.created_time, link: x.permalink_url, resim: x.full_picture || null,
    tepki: x.reactions?.summary?.total_count ?? 0, yorum: x.comments?.summary?.total_count ?? 0, paylasim: x.shares?.count ?? 0 }));
  const ins = {};
  for (const m of ['page_media_view', 'page_total_media_view_unique', 'page_post_engagements', 'page_views_total', 'page_daily_follows_unique', 'page_video_views']) {
    const i = await fb(env, `/${s.id}/insights`, { metric: m, period: 'day', date_preset: 'last_28d' });
    if (i.data?.[0]) ins[m] = i.data[0].values.reduce((a, v) => a + (+v.value || 0), 0);
  }
  const o = { t: Date.now(), hesap: { ad: h.name, link: h.link, takipci: h.followers_count ?? null, begeni: h.fan_count ?? null, resim: h.picture?.data?.url || null }, gonderi, ins28: ins };
  await env.KAYIT.put('fb:istat', JSON.stringify(o));
  return o;
}

// ---- Shopier (KAYIT shopier:pat = {token}) → shopier:istat {t, siparis, ciro, bekleyen, son[]}; yeni siparişte log ----
// Dijital teslim: KAYIT urun:esle = {<shopier ürün id>: {ad, dosyalar:[KV adı]}}, dosyalar KAYIT 'urun:dosya:<ad>' (PDF).
// Yeni siparişte alıcı e-postasına Resend ile PDF eki gider (KAYIT resend:anahtar). Teslim edilenler shopier:teslim.
const b64 = buf => { const u = new Uint8Array(buf); let s = ''; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode(...u.subarray(i, i + 0x8000)); return btoa(s); };
function epostaBul(o) {
  for (const k of ['email', 'buyerEmail']) if (typeof o?.[k] === 'string' && o[k].includes('@')) return o[k];
  for (const k of ['shippingInfo', 'billingInfo', 'buyer', 'customer', 'shippingAddress', 'billingAddress']) { const e = o?.[k]?.email; if (typeof e === 'string' && e.includes('@')) return e; }
  const m = JSON.stringify(o).match(/[\w.+-]+@[\w-]+\.[\w.-]+/); return m ? m[0] : null;
}
async function teslimEt(env, o) {
  const esle = JSON.parse((await env.KAYIT.get('urun:esle')) || '{}'), js = JSON.stringify(o);
  const urunler = Object.entries(esle).filter(([id]) => js.includes(id)).map(([, u]) => u);
  if (!urunler.length) return { hata: 'eşleşen dijital ürün yok' };
  const kime = epostaBul(o); if (!kime) return { hata: 'alıcı e-postası yok' };
  const rs = JSON.parse((await env.KAYIT.get('resend:anahtar')) || 'null'); if (!rs) return { hata: 'Resend anahtarı yok' };
  const ek = [];
  for (const u of urunler) for (const d of u.dosyalar) { const b = await env.KAYIT.get('urun:dosya:' + d, 'arrayBuffer'); if (b) ek.push({ filename: d, content: b64(b) }); }
  const ad = urunler.map(u => u.ad).join(', ');
  const html = `<div style="font-family:Georgia,serif;max-width:560px;margin:auto;color:#222"><h2 style="color:#1b2a4a">🌙 Siparişin hazır</h2>
<p>Merhaba,</p><p><b>${ad}</b> siparişin için çok teşekkür ederiz. Dosyaların bu e-postanın ekinde (PDF).</p>
${urunler.map(u => u.not ? `<p><b>${u.ad}:</b> ${u.not}</p>` : '').join('') || '<p>• <b>Renkli</b> sürüm ekranda ve renkli baskıda güzel görünür.<br>• <b>Mürekkep dostu</b> sürüm ev yazıcısı için açık renklidir.<br>A4 kâğıda %100 ölçekle yazdır, kesim çizgilerinden kes.</p>'}
<p>Desteğin sayesinde yeni videolar hazırlamaya devam ediyoruz 🤍</p><p>Hayırlı geceler,<br><b>Nur Gecesi</b><br>
<a href="https://www.youtube.com/@nurgecesi">YouTube</a> · <a href="https://www.instagram.com/nur_gecesi">Instagram</a></p>
<p style="font-size:12px;color:#888">Bir sorun olursa Shopier sipariş sayfasından satıcıya mesaj gönderebilirsin.</p></div>`;
  const r = await fetch('https://api.resend.com/emails', { method: 'POST', headers: { Authorization: 'Bearer ' + rs.token, 'content-type': 'application/json' },
    body: JSON.stringify({ from: 'Nur Gecesi <siparis@ascdijital.com>', to: [kime], subject: '🌙 Siparişin: ' + ad, html, attachments: ek }) });
  const j = await r.json().catch(() => ({}));
  return j.id ? { id: j.id, kime: kime.replace(/^(.).*(@.*)$/, '$1***$2'), ek: ek.length } : { hata: j.message || 'Resend HTTP ' + r.status };
}

async function shopierIstat(env) {
  const pat = JSON.parse((await env.KAYIT.get('shopier:pat')) || 'null'); if (!pat) return null;
  const r = await fetch('https://api.shopier.com/v1/orders?limit=50', { headers: { Authorization: 'Bearer ' + pat.token } });
  if (!r.ok) { const o = { t: Date.now(), hata: 'Shopier HTTP ' + r.status }; await env.KAYIT.put('shopier:istat', JSON.stringify(o)); return o; }
  const L = await r.json(); const liste = Array.isArray(L) ? L : (L.data || L.orders || []);
  const tutar = o => +(o.totals?.total ?? o.total ?? o.totalPrice ?? o.price ?? 0) || 0;
  const durum = o => String(o.status ?? o.fulfillmentStatus ?? o.shippingStatus ?? '');
  const son = liste.slice(0, 15).map(o => ({ id: String(o.id ?? o.orderId ?? ''), zaman: o.dateCreated ?? o.createdAt ?? o.date ?? null, tutar: tutar(o), durum: durum(o),
    urun: (o.lineItems || o.products || o.items || []).map(x => x.title || x.name || '').join(', ').slice(0, 80) }));
  const eski = JSON.parse((await env.KAYIT.get('shopier:istat')) || '{}'), bilinen = new Set((eski.son || []).map(x => x.id));
  for (const x of son) if (eski.t && !bilinen.has(x.id)) await log(env, `Shopier: yeni sipariş ${x.id} (${x.tutar} TL) ${x.urun}`);
  const teslim = JSON.parse((await env.KAYIT.get('shopier:teslim')) || '{}'); let td = false;
  for (const o of liste.slice(0, 20)) {
    const id = String(o.id ?? o.orderId ?? ''); if (!id || teslim[id]?.id) continue;
    if ((teslim[id]?.deneme || 0) >= 3) continue;
    const t = await teslimEt(env, o).catch(e => ({ hata: String(e.message || e) }));
    teslim[id] = { ...t, deneme: (teslim[id]?.deneme || 0) + 1, zaman: Date.now() }; td = true;
    await log(env, `Shopier ${id}: ${t.id ? 'PDF gönderildi ' + t.kime : 'TESLİM HATASI: ' + t.hata}`);
  }
  if (td) await env.KAYIT.put('shopier:teslim', JSON.stringify(teslim));
  const o = { t: Date.now(), siparis: liste.length, ciro: Math.round(liste.reduce((a, x) => a + tutar(x), 0) * 100) / 100,
    bekleyen: liste.filter(x => !(teslim[String(x.id ?? x.orderId ?? '')]?.id)).length, son: son.map(x => ({ ...x, teslim: teslim[x.id]?.id ? 'gönderildi' : teslim[x.id]?.hata || 'bekliyor' })) };
  await env.KAYIT.put('shopier:istat', JSON.stringify(o));
  return o;
}

async function istatistik(env, hs = 'ng') {
  const IGH = HESAP[hs].id, ap = (yol, p, m) => api(env, yol, p, m, hs);
  // Hesabın TÜM gönderileri (sayfalı). Workers'ta çağrı başına ~50 alt istek sınırı var: insights'ı her turda
  // en yeni 12 + en eski güncellenmiş 15 gönderi için yenile, diğerlerinin önceki değeri korunur.
  const h = await ap(`/${IGH}`, { fields: 'username,followers_count,follows_count,media_count,profile_picture_url' });
  if (h.error) return { hata: h.error };
  const eski = JSON.parse((await env.KAYIT.get(HESAP[hs].istat)) || '{}'), onceki = Object.fromEntries((eski.medya || []).map(x => [x.id, x]));
  const ham = []; let sayfa = { fields: 'id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count,thumbnail_url,media_url', limit: '100' };
  for (let k = 0; k < 5; k++) {
    const m = await ap(`/${IGH}/media`, sayfa); ham.push(...(m.data || []));
    const sonraki = m.paging?.cursors?.after; if (!m.paging?.next || !sonraki) break; sayfa = { ...sayfa, after: sonraki };
  }
  const yenile = new Set([...ham.slice(0, 12).map(x => x.id), ...ham.slice(12).sort((a, b) => (onceki[a.id]?.it || 0) - (onceki[b.id]?.it || 0)).slice(0, 15).map(x => x.id)]);
  const medya = [];
  for (const x of ham) {
    const o = onceki[x.id] || {}; let { izlenme = null, erisim = null, kaydetme = null, paylasim = null, it = 0 } = o;
    if (yenile.has(x.id)) {
      let i = await ap(`/${x.id}/insights`, { metric: 'views,reach,saved,shares' });
      if (i.error && hs === 'ng') i = await ap(`/${x.id}/insights`, { metric: 'views' });
      const d = Object.fromEntries((i.data || []).map(q => [q.name, q.values?.[0]?.value ?? q.total_value?.value ?? null]));
      izlenme = d.views ?? izlenme; erisim = d.reach ?? erisim; kaydetme = d.saved ?? kaydetme; paylasim = d.shares ?? paylasim; it = Date.now();
    }
    medya.push({ id: x.id, tur: x.media_product_type === 'REELS' ? 'reels' : x.media_type === 'CAROUSEL_ALBUM' ? 'kaydirmali' : 'gorsel', link: x.permalink, zaman: x.timestamp,
      metin: (x.caption || '').split('\n')[0].slice(0, 90), begeni: x.like_count ?? 0, yorum: x.comments_count ?? 0, izlenme, erisim, kaydetme, paylasim, it, resim: x.thumbnail_url || x.media_url || null });
  }
  const o = { t: Date.now(), hesap: h, medya };
  await env.KAYIT.put(HESAP[hs].istat, JSON.stringify(o));
  return o;
}

async function calis(env, zorla) {
  // bekçi EN ÖNCE: büyük YouTube yüklemesi (1,8 GB) işleyicinin süresini doldurunca sonda kalan bekçi hiç çalışmıyordu (24 Ara)
  const uy = new Date().getUTCMinutes() < 10 ? await bekci(env).catch(e => 'hata: ' + e) : null;
  const yt = await ytCalis(env, log).catch(e => 'hata: ' + e);  // önce YouTube (CPU süresi istatistikte dolmasın)
  const s = await sira(env);
  let degisti = false;
  for (const g of s) {
    if (g.durum === 'yayinda' && g.silZaman && Date.now() > g.silZaman) {  // Facebook de çektikten sonra geçici medyayı sil
      for (const d of [...g.dosyalar, g.kapak].filter(Boolean)) await env.KAYIT.delete('m:' + d);
      delete g.silZaman; degisti = true; continue;
    }
    if (!['bekliyor', 'isleniyor', 'cocuk'].includes(g.durum)) continue;
    try { if (await ilerlet(env, g)) degisti = true; }
    catch (e) { g.durum = 'hata'; g.hata = String(e.message || e); degisti = true; }
  }
  if (degisti) await env.KAYIT.put('ng:sira', JSON.stringify(s));
  const d = new Date();
  let ist = null;
  if (zorla || d.getUTCMinutes() < 10 || degisti && s.some(g => hsp(g) === 'ng' && Date.now() - (g.yayin || 0) < 6e5)) ist = await istatistik(env).catch(e => ({ hata: String(e) }));
  if (zorla || d.getUTCMinutes() >= 10 && d.getUTCMinutes() < 20 || degisti && s.some(g => hsp(g) === 'ati' && Date.now() - (g.yayin || 0) < 6e5)) await istatistik(env, 'ati').catch(() => null);
  if (zorla || d.getUTCMinutes() >= 40 && d.getUTCMinutes() < 50 || degisti && s.some(g => hsp(g) === 'as' && Date.now() - (g.yayin || 0) < 6e5)) await istatistik(env, 'as').catch(() => null);
  let fbi = null;
  if (zorla || (d.getUTCMinutes() >= 30 && d.getUTCMinutes() < 40)) fbi = await fbIstat(env).catch(e => ({ hata: String(e) }));
  let shp = null;
  if (zorla || d.getUTCMinutes() >= 20 && d.getUTCMinutes() < 30 || d.getUTCMinutes() >= 50) shp = await shopierIstat(env).catch(e => ({ hata: String(e) }));
  return { adet: s.length, durumlar: s.map(g => g.durum), ist: ist && (ist.hata || 'ok'), fb: fbi && (fbi.hata || 'ok'), shp: shp && (shp.hata || 'ok'), yt, uy };
}

export default {
  async scheduled(ev, env, ctx) { ctx.waitUntil(calis(env, false)); },
  async fetch(req, env, ctx) {
    const u = new URL(req.url);
    if (u.pathname.startsWith('/gh/')) {  // Studio'ya yükleme için: repo release dosyasını (hazir/shorts) CORS ile aktarır
      const [, , etiket, ...ad] = u.pathname.split('/');
      const CORS = { 'Access-Control-Allow-Origin': 'https://studio.youtube.com' };
      if (!['hazir', 'shorts'].includes(etiket) || !/^[\w.-]+\.(mp4|jpg)$/.test(ad.join('/'))) return new Response('yok', { status: 404, headers: CORS });
      const r = await fetch(`https://github.com/AtiGameStudio/dusk-atlas/releases/download/${etiket}/${ad.join('/')}`, { redirect: 'follow' });
      const h = new Headers(CORS); for (const k of ['content-type', 'content-length']) if (r.headers.get(k)) h.set(k, r.headers.get(k));
      return new Response(r.body, { status: r.status, headers: h });
    }
    if (u.pathname.startsWith('/m/')) {
      const ad = decodeURIComponent(u.pathname.slice(3));
      const m = await env.KAYIT.getWithMetadata('m:' + ad, 'arrayBuffer');
      if (!m.value || u.searchParams.get('k') !== m.metadata?.k) return new Response('yok', { status: 404 });
      return new Response(m.value, { headers: { 'content-type': m.metadata.tip || 'application/octet-stream', 'content-length': String(m.value.byteLength) } });
    }
    // panel "şimdi çalıştır" (ofis Pages Function çağırır)
    // elle Facebook paylaşımı (dış https dosya adresleriyle): {tur, dosyalar:[url], metin}
    if (u.pathname === '/fbelle' && req.method === 'POST' && env.PANEL_ANAHTAR && req.headers.get('x-anahtar') === env.PANEL_ANAHTAR) {
      const g = await req.json(); return Response.json(await fbPaylas(env, g));
    }
    if (u.pathname === '/fbistat' && env.PANEL_ANAHTAR && req.headers.get('x-anahtar') === env.PANEL_ANAHTAR) return Response.json(await fbIstat(env));
    if (u.pathname === '/calis' && env.PANEL_ANAHTAR && req.headers.get('x-anahtar') === env.PANEL_ANAHTAR) {
      return Response.json(await calis(env, u.searchParams.has('hepsi')));  // cron da buradan gelir: hepsi birden çekilirse 50 alt istek sınırı doluyor, ati/as/fb/shopier boş kalıyordu (1 Oca 2027)
    }
    return new Response('Nur Gecesi', { status: 200 });
  },
};
