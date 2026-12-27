// YouTube yükleyici (bulut). Kuyruk KV KAYIT 'yt:sira': [{id, kanal, kaynak, kapak, baslik, aciklama, etiketler, kategori, dil,
//   yayin (ISO, planlı) | null (hemen herkese açık), cocuk, eski_sil, durum: bekliyor|yukleniyor|kapak|tamam|hata, ...}]
// kaynak/kapak = "<release etiketi>/<dosya>" (dusk-atlas release'i). Video GitHub'dan parça parça (Range) okunup
// YouTube resumable yüklemesine akar; bir çalışmada en çok PARCA bayt, kalan sonraki cron'da (2 GB'lık videolar da olur).
// Kanal token'ı: KV 'yt:oauth' (ng) / 'yt:oauth:<kanal>' (nurgecesi/yt_giris.py yazar).

const PARCA = 64 * 1024 * 1024;  // 256 KiB'nin katı
const GH = 'https://github.com/AtiGameStudio/dusk-atlas/releases/download/';

async function ytToken(env, kanal) {
  const o = JSON.parse((await env.KAYIT.get(kanal && kanal !== 'ng' ? 'yt:oauth:' + kanal : 'yt:oauth')) || 'null');
  if (!o) throw new Error('YouTube bağlı değil: ' + kanal);
  const r = await fetch('https://oauth2.googleapis.com/token', { method: 'POST', body: new URLSearchParams({
    client_id: o.client_id, client_secret: o.client_secret, refresh_token: o.refresh_token, grant_type: 'refresh_token' }) });
  const j = await r.json();
  if (!j.access_token) throw new Error('token: ' + JSON.stringify(j).slice(0, 200));
  return j.access_token;
}

async function boyut(kaynak) {
  const r = await fetch(GH + kaynak, { headers: { Range: 'bytes=0-0' }, redirect: 'follow' });
  const cr = r.headers.get('content-range');  // bytes 0-0/12345
  if (r.body) await r.body.cancel();
  if (!cr) throw new Error('boyut yok: ' + kaynak + ' HTTP ' + r.status);
  return +cr.split('/')[1];
}

// <ad>.txt: "=== BAŞLIK ===" ya da "BAŞLIK:" bölümleri
function txtAyir(m) {
  const b = {}; let c = null;
  for (const st of m.split(/\r?\n/)) {
    const h = st.trim().match(/^(?:=== ?(.+?) ?===|([A-ZÇĞİÖŞÜ ]{4,}(?: \((?:EN|TR)\))?):)$/);
    if (h) { c = (h[1] || h[2]).trim(); b[c] = []; continue; }
    if (/^--- .+ ---$/.test(st.trim())) { c = null; continue; }  // "--- Turkce ceviri ---" ayracı
    if (c) b[c].push(st);
  }
  const al = (...k) => { for (const x of k) if (b[x]) return b[x].join('\n').trim(); return ''; };
  const trB = al('BAŞLIK (TR çeviri)', 'BASLIK (TR)'), trA = al('AÇIKLAMA (TR çeviri)', 'ACIKLAMA (TR)');
  return { baslik: al('BAŞLIK', 'TITLE', 'TITLE (EN)'), aciklama: al('AÇIKLAMA', 'DESCRIPTION', 'DESCRIPTION (EN)'),
    yerel: trB ? { tr: { title: trB.slice(0, 100), description: trA } } : null,
    etiketler: al('ETİKETLER', 'TAGS').replace(/\n/g, ',').split(',').map(t => t.trim()).filter(Boolean) };
}
function bolum00(a, dil) {
  const s = a.split('\n'), i = s.findIndex(x => /^\d{1,2}:\d{2}(:\d{2})?\s/.test(x));
  if (i >= 0 && !/^0?0:00\s/.test(s[i])) s.splice(i, 0, dil === 'tr' ? '00:00 Giriş' : '00:00 Intro');
  return s.join('\n');
}
// Dosyalar hazır mı? (kalite raporu GEÇTİ, metin) — değilse 30 dk sonra tekrar bak
async function hazirMi(g) {
  if (g.kalite) {
    const r = await fetch(GH + g.kalite, { redirect: 'follow' });
    if (!r.ok) return false;
    const t = await r.text();
    if (!/GEÇTİ/.test(t.split('\n')[0])) { g.durum = 'hata'; g.hata = 'Kalite kontrolünden KALDI: ' + t.split('\n').slice(0, 4).join(' | '); return false; }
  }
  if (!g.baslik && g.txt) {
    const r = await fetch(GH + g.txt, { redirect: 'follow' });
    if (!r.ok) return false;
    const x = txtAyir(await r.text());
    if (!x.baslik) throw new Error('metinde başlık yok: ' + g.txt);
    if (x.baslik.length > 100) throw new Error('başlık 100 karakteri aşıyor');
    g.baslik = x.baslik; g.aciklama = bolum00(x.aciklama, g.dil || 'tr'); g.etiketler = x.etiketler;
    if (x.yerel && (g.dil || 'tr') !== 'tr') g.yerel = x.yerel;
    while (g.etiketler.join(', ').length > 480) g.etiketler.pop();
  }
  const r = await fetch(GH + g.kaynak, { method: 'HEAD', redirect: 'follow' });
  return r.ok;
}

async function baslat(env, g, tok) {
  g.boyut = await boyut(g.kaynak);
  // yayın saati geçmiş ya da 20 dk'dan yakınsa planlama yerine doğrudan herkese açık yükle (geçmiş publishAt hata verir)
  const plan = g.yayin && new Date(g.yayin).getTime() > Date.now() + 20 * 60000;
  const status = { privacyStatus: plan ? 'private' : (g.gizlilik || 'public'), selfDeclaredMadeForKids: !!g.cocuk, embeddable: true };
  if (plan) status.publishAt = new Date(g.yayin).toISOString();
  const govde = { snippet: { title: g.baslik, description: g.aciklama || '', tags: g.etiketler || [], categoryId: g.kategori || '22',
    defaultLanguage: g.dil || 'tr', defaultAudioLanguage: g.dil || 'tr' }, status };
  if (g.yerel) govde.localizations = g.yerel;
  const r = await fetch(`https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status${g.yerel ? ',localizations' : ''}&notifySubscribers=true`, {
    method: 'POST', body: JSON.stringify(govde), headers: { Authorization: 'Bearer ' + tok, 'Content-Type': 'application/json; charset=UTF-8',
      'X-Upload-Content-Length': String(g.boyut), 'X-Upload-Content-Type': 'video/mp4' } });
  if (!r.ok) throw new Error('başlat HTTP ' + r.status + ': ' + (await r.text()).slice(0, 300));
  g.yer = r.headers.get('location'); g.ofset = 0; g.durum = 'yukleniyor';
}

async function parcaGonder(g, tok) {
  const a = g.ofset, b = Math.min(g.boyut, a + PARCA) - 1, n = b - a + 1;
  const kay = await fetch(GH + g.kaynak, { headers: { Range: `bytes=${a}-${b}` }, redirect: 'follow' });
  if (kay.status !== 206 && !(a === 0 && kay.status === 200 && n === g.boyut)) throw new Error('kaynak HTTP ' + kay.status);
  const { readable, writable } = new FixedLengthStream(n);
  kay.body.pipeTo(writable);
  const r = await fetch(g.yer, { method: 'PUT', body: readable, headers: { Authorization: 'Bearer ' + tok,
    'Content-Length': String(n), 'Content-Range': `bytes ${a}-${b}/${g.boyut}` } });
  if (r.status === 308) {
    const rg = r.headers.get('range');  // bytes=0-X
    g.ofset = rg ? +rg.split('-')[1] + 1 : 0;
    return false;
  }
  if (r.ok) { const v = await r.json(); g.video = v.id; g.durum = g.kapak ? 'kapak' : 'son'; return true; }
  if (r.status === 404 || r.status === 410) { g.durum = 'bekliyor'; g.yer = null; throw new Error('yükleme oturumu düştü, baştan'); }
  throw new Error('parça HTTP ' + r.status + ': ' + (await r.text()).slice(0, 300));
}

// Kopan yüklemede YouTube'un aldığı son baytı sor
async function durumSor(g, tok) {
  const r = await fetch(g.yer, { method: 'PUT', headers: { Authorization: 'Bearer ' + tok, 'Content-Length': '0', 'Content-Range': `bytes */${g.boyut}` } });
  if (r.status === 308) { const rg = r.headers.get('range'); g.ofset = rg ? +rg.split('-')[1] + 1 : 0; return; }
  if (r.ok) { const v = await r.json(); g.video = v.id; g.durum = g.kapak ? 'kapak' : 'son'; return; }
  if (r.status === 404 || r.status === 410) { g.durum = 'bekliyor'; g.yer = null; g.ofset = 0; }
}

async function kapakKoy(g, tok) {
  const k = await fetch(GH + g.kapak, { redirect: 'follow' });
  if (!k.ok) throw new Error('kapak indirilemedi HTTP ' + k.status);
  const r = await fetch(`https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=${g.video}`, {
    method: 'POST', body: await k.arrayBuffer(), headers: { Authorization: 'Bearer ' + tok, 'Content-Type': 'image/jpeg' } });
  if (r.status === 403) { g.kapak_bekliyor = true; g.uyari = 'kapak konamadı (kanal telefonla doğrulanmamış); video yüklendi'; g.durum = 'son'; return; }
  if (!r.ok) throw new Error('kapak HTTP ' + r.status + ': ' + (await r.text()).slice(0, 300));
  g.durum = 'son';
}

async function sonIs(g, tok) {
  if (g.eski_sil) {
    const r = await fetch(`https://www.googleapis.com/youtube/v3/videos?id=${g.eski_sil}`, { method: 'DELETE', headers: { Authorization: 'Bearer ' + tok } });
    if (!r.ok && r.status !== 404) throw new Error('eski silinemedi HTTP ' + r.status);
    g.silindi = g.eski_sil;
  }
  g.durum = 'tamam'; g.bitti = Date.now();
}

// Sadece bu işi güncel kuyruğa yaz (arada eklenen işler kaybolmasın)
async function kaydet(env, g) {
  const t = JSON.parse((await env.KAYIT.get('yt:sira')) || '[]'), i = t.findIndex(x => x.id === g.id);
  if (i >= 0) { t[i] = g; await env.KAYIT.put('yt:sira', JSON.stringify(t)); }
}

// Bir çalışmada en fazla bir iş, bir adım (parça). Dönüş: değişti mi.
export async function ytCalis(env, log) {
  const s = JSON.parse((await env.KAYIT.get('yt:sira')) || '[]');
  const g = s.find(x => ['yukleniyor', 'kapak', 'son'].includes(x.durum)) || s.filter(x => x.durum === 'bekliyor' && (!x.bekle || Date.parse(x.bekle) <= Date.now()))
    .sort((a, b) => Date.parse(a.yayin || 0) - Date.parse(b.yayin || 0))[0];
  if (!g) return false;
  try {
    const tok = await ytToken(env, g.kanal);
    if (g.durum === 'bekliyor') {
      if (!(await hazirMi(g))) { if (g.durum === 'bekliyor') g.bekle = new Date(Date.now() + 30 * 60e3).toISOString(); await kaydet(env, g); return true; }
      await baslat(env, g, tok);
    }
    else if (g.durum === 'yukleniyor' && g.yer) await durumSor(g, tok);
    if (g.durum === 'yukleniyor') {
      const t0 = Date.now();
      while (g.durum === 'yukleniyor' && Date.now() - t0 < 4 * 60 * 1000) await parcaGonder(g, tok);
    }
    if (g.durum === 'kapak') await kapakKoy(g, tok);
    if (g.durum === 'son') { await sonIs(g, tok); await log(env, `YouTube: ${(g.baslik || '').slice(0, 50)} yüklendi (${g.video})`); }
    g.hata = null;
  } catch (e) {
    g.hata = String(e.message || e);
    if (/quotaExceeded|uploadLimitExceeded|dailyLimitExceeded/.test(g.hata)) {  // günlük kota: ertesi gün 11:15 TR (kota 00:00 PT'de sıfırlanır)
      const y = new Date(); y.setUTCHours(8, 15, 0, 0); if (y <= new Date()) y.setUTCDate(y.getUTCDate() + 1);
      g.bekle = y.toISOString(); g.yer = null; g.ofset = 0; if (g.durum === 'yukleniyor') g.durum = 'bekliyor';
      await kaydet(env, g); return true;
    }
    g.deneme = (g.deneme || 0) + 1;
    if (g.deneme >= 5) { g.durum = 'hata'; await log(env, `YouTube HATA: ${(g.baslik || g.kaynak).slice(0, 40)}: ${g.hata.slice(0, 120)}`); }
  }
  await kaydet(env, g);
  return true;
}
