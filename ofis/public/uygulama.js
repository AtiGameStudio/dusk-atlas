// Nur Gecesi Paneli
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const TUR = { reels: 'Reels', gorsel: 'Görsel', kaydirmali: 'Kaydırmalı', hikaye: 'Hikâye' };
const DURUM = { bekliyor: 'Zamanlandı', isleniyor: 'Yükleniyor', yayinda: 'Yayında', hata: 'Hata', planli: 'Planlandı', yuklenecek: 'Sen yükle' };
const gunAd = d => d.toLocaleDateString('tr-TR', { weekday: 'long', day: 'numeric', month: 'long' });
const saat = d => d.toLocaleTimeString('tr-TR', { hour: '2-digit', minute: '2-digit' });
const kisa = d => d.toLocaleDateString('tr-TR', { day: 'numeric', month: 'short' }) + ' ' + saat(d);
const sayiYaz = n => n == null ? '–' : n >= 1000 ? (n / 1000).toFixed(1).replace('.0', '') + 'B' : String(n);
let V = null;

function bildir(m) { const b = $('#bildirim'); b.textContent = m; b.classList.add('acik'); clearTimeout(b._t); b._t = setTimeout(() => b.classList.remove('acik'), 2600); }
async function post(yol, veri) {
  const r = await fetch(yol, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(veri) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.hata || 'Hata');
  return j;
}

function sayilar() {
  const h = V.istat?.hesap, m = V.istat?.medya || [];
  const izl = m.reduce((a, x) => a + (x.izlenme || 0), 0);
  const ig = V.ig.bagli ? '<span class="tamam">● bağlı</span>' : '<span style="color:var(--kirmizi)">● bağlı değil</span>';
  $('#sayilar').innerHTML = `
    <div class="sayi"><b>${sayiYaz(h?.followers_count)}</b><span>takipçi</span></div>
    <div class="sayi"><b>${sayiYaz(h?.media_count)}</b><span>gönderi</span></div>
    <div class="sayi"><b>${sayiYaz(m.length ? izl : null)}</b><span>izlenme (son 12)</span></div>
    <div class="sayi"><span>Instagram</span> ${ig}</div>`;
}

function senden() {
  const t = V.tamamlar || {};
  const isler = (V.nur.senden || []).filter(g => !t[g.id] && !(g.ozel === 'ig-baglan' && V.ig.bagli));
  if (!isler.length) { $('#senden').innerHTML = '<div class="bos tamam">✓ Şu an senden bir şey beklenmiyor.</div>'; return; }
  $('#senden').innerHTML = isler.map(g => `
    <div class="kart gorev" data-id="${esc(g.id)}">
      <h3>${esc(g.baslik)}</h3><p>${esc(g.nasil)}</p>
      <div class="satir">
        ${g.link ? `<a class="btn" href="${esc(g.link)}" target="_blank" rel="noopener">${esc(g.linkAd || 'Aç')} ↗</a>` : ''}
        ${g.ozel === 'ig-baglan'
          ? `<input class="metin" id="anahtar" placeholder="Anahtarı buraya yapıştır" autocomplete="off"><button class="btn ana" id="bagla">Bağla</button>`
          : (g.secenekler || ['Yaptım']).map(s => `<button class="btn ana" data-yap="${esc(s)}">${esc(s)}</button>`).join('')}
      </div>
    </div>`).join('');
}

function takvim() {
  const simdi = Date.now(), son = simdi + 7 * 864e5, ol = [];
  for (const g of V.sira) { const d = new Date(g.zaman); if (+d > simdi - 36e5 && +d < son) ol.push({ d, p: 'ig', ad: `${TUR[g.tur] || g.tur} · ${g.baslik}`, s: g.durum }); }
  for (const y of V.nur.youtube || []) { const d = new Date(y.zaman + ':00+03:00'); if (+d > simdi - 36e5 && +d < son) ol.push({ d, p: 'yt', ad: y.ad, s: y.durum }); }
  ol.sort((a, b) => a.d - b.d);
  if (!ol.length) { $('#takvim').innerHTML = '<div class="bos">Önümüzdeki 7 günde planlı paylaşım yok.</div>'; return; }
  const gunler = {};
  for (const o of ol) (gunler[gunAd(o.d)] ||= []).push(o);
  $('#takvim').innerHTML = Object.entries(gunler).map(([g, l]) => `<div class="gun"><h4>${g}</h4>${l.map(o => `
    <div class="olay"><span class="saat">${saat(o.d)}</span><span class="rozet r-${o.p}">${o.p === 'yt' ? 'YouTube' : 'Instagram'}</span>
    <span class="ad">${esc(o.ad)}</span><span class="durum d-${o.s}">${DURUM[o.s] || o.s}</span></div>`).join('')}</div>`).join('');
}

function sira() {
  const l = V.sira.filter(g => g.durum !== 'yayinda' || Date.now() - (g.yayin || 0) < 3 * 864e5);
  if (!l.length) { $('#sira').innerHTML = `<div class="bos">Kuyruk boş.${V.ig.bagli ? '' : ' Instagram bağlanınca gönderiler buraya gelir.'}</div>`; return; }
  $('#sira').innerHTML = l.map(g => {
    const resim = g.kapak || (g.dosyalar || []).find(d => !/\.mp4$/.test(d));
    return `<div class="kart gonderi" data-id="${esc(g.id)}">
      ${resim ? `<img loading="lazy" src="/api/medya/${encodeURIComponent(resim)}" alt="">` : '<div class="yer"></div>'}
      <div class="ic">
        <div class="bas">${esc(g.baslik)}</div>
        <div class="alt">${TUR[g.tur] || g.tur} · ${kisa(new Date(g.zaman))} · <span class="durum d-${g.durum}">${DURUM[g.durum]}</span></div>
        ${g.hata ? `<div class="hata">${esc(g.hata)}</div>` : ''}
        <div class="satir">
          ${g.durum === 'bekliyor' ? '<button class="btn kucuk" data-ig="simdi">Şimdi paylaş</button>' : ''}
          ${g.durum === 'hata' ? '<button class="btn kucuk ana" data-ig="tekrar">Tekrar dene</button>' : ''}
          ${g.link ? `<a class="btn kucuk" href="${esc(g.link)}" target="_blank" rel="noopener">Gönderiyi aç ↗</a>` : ''}
          ${g.durum !== 'isleniyor' && g.durum !== 'yayinda' ? '<button class="btn kucuk" data-ig="sil">Sil</button>' : ''}
        </div>
      </div></div>`;
  }).join('');
}

function son() {
  const m = V.istat?.medya || [];
  $('#son').innerHTML = m.length ? m.map(x => `<a class="medya" href="${esc(x.link)}" target="_blank" rel="noopener">
    ${x.resim ? `<img loading="lazy" src="${esc(x.resim)}" alt="">` : '<img alt="">'}
    <div><span>▶ ${sayiYaz(x.izlenme)}</span><span>♥ ${sayiYaz(x.begeni)}</span><span>💬 ${sayiYaz(x.yorum)}</span></div></a>`).join('')
    : `<div class="bos">${V.ig.bagli ? 'İstatistikler en geç 1 saat içinde gelir.' : 'Instagram bağlanınca burada görünür.'}</div>`;
}

function yt() {
  const l = V.nur.youtube || [];
  $('#yt').innerHTML = `<table>${l.map(y => { const d = new Date(y.zaman + ':00+03:00');
    return `<tr class="${+d < Date.now() ? 'gecti' : ''}"><td class="k">${esc(y.kod)}</td><td>${esc(y.ad)}</td><td class="z">${kisa(d)}</td><td class="s"><span class="durum d-${y.durum}">${DURUM[y.durum] || y.durum}</span></td></tr>`; }).join('')}</table>`;
}

function log() {
  $('#log').innerHTML = (V.log || []).slice(0, 12).map(x => `<li>${kisa(new Date(x.t))} — ${esc(x.s)}</li>`).join('') || '<li>Henüz işlem yok.</li>';
}

async function yukle() {
  V = await (await fetch('/api/panel')).json();
  $('#ozet').textContent = V.nur.ozet || '';
  sayilar(); senden(); takvim(); sira(); son(); yt(); log();
}

document.addEventListener('click', async e => {
  const b = e.target.closest('button'); if (!b) return;
  const kart = b.closest('[data-id]'), id = kart?.dataset.id;
  try {
    if (b.dataset.yap) { b.disabled = true; await post('/api/tamam', { id, ne: kart.querySelector('h3').textContent, cevap: b.dataset.yap }); bildir('Kaydedildi, teşekkürler ✓'); }
    else if (b.id === 'bagla') {
      b.disabled = true;
      await post('/api/anahtar', { anahtar: $('#anahtar').value });
      for (let i = 20; i > 0; i--) { b.textContent = `Hazırlanıyor… ${i}`; await new Promise(r => setTimeout(r, 1000)); }
      location.href = '/baglan'; return;
    }
    else if (b.dataset.ig) {
      if (b.dataset.ig === 'sil' && !confirm('Bu gönderi kuyruktan silinsin mi?')) return;
      b.disabled = true; await post('/api/ig/' + b.dataset.ig, { id });
      bildir({ simdi: 'Paylaşılıyor, 1–2 dk sürer', tekrar: 'Tekrar deneniyor', sil: 'Silindi' }[b.dataset.ig]);
    }
    await yukle();
  } catch (err) { b.disabled = false; bildir(err.message); }
});

const q = new URLSearchParams(location.search);
if (q.has('baglandi')) { bildir(q.get('baglandi') === '1' ? 'Instagram bağlandı ✓' : 'Bağlantı kuruldu ama yayın izni doğrulanamadı'); history.replaceState(null, '', '/'); }
yukle();
setInterval(() => document.visibilityState === 'visible' && yukle(), 60000);
