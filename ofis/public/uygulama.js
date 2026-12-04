// Para Ofisi: sayfalar, veri, düğmeler
const REPO = 'AtiGameStudio/dusk-atlas';
const TR = { timeZone: 'Europe/Istanbul' };
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const D = { durum: null, kosular: [], surumler: {}, ofis: null };
const DURUMLAR = { calisiyor: 'Çalışıyor', hazirlaniyor: 'Hazırlanıyor', sirada: 'Sırada', beklemede: 'Beklemede', durdu: 'Durduruldu' };

// ---------- yardımcılar ----------
function tarih(s, saatli = true) { return new Date(s).toLocaleString('tr-TR', { ...TR, day: 'numeric', month: 'long', weekday: 'long', ...(saatli ? { hour: '2-digit', minute: '2-digit' } : {}) }); }
function once(s) {
  const d = (Date.now() - new Date(s)) / 60000;
  if (d < 1) return 'az önce'; if (d < 60) return Math.round(d) + ' dk önce';
  if (d < 1440) return Math.round(d / 60) + ' saat önce'; return Math.round(d / 1440) + ' gün önce';
}
function sure(s) { const d = (Date.now() - new Date(s)) / 60000; return d < 60 ? Math.round(d) + ' dk' : (d / 60).toFixed(1) + ' saat'; }
function bildir(m) { const b = $('#bildirim'); b.textContent = m; b.classList.add('goster'); setTimeout(() => b.classList.remove('goster'), 1600); }

// ---------- "yaptım" kayıtları: sunucu (KV) varsa orada, yoksa bu tarayıcıda ----------
const yerel = JSON.parse(localStorage.getItem('tamamlar') || '{}');
function tamamMi(id) { return !!(yerel[id] || (D.durum && D.durum._tamamlar && D.durum._tamamlar[id])); }
async function tamamla(id, ne, cevap) {
  yerel[id] = { zaman: new Date().toISOString(), ne, cevap: cevap || null };
  localStorage.setItem('tamamlar', JSON.stringify(yerel));
  try { await fetch('/api/tamam', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ id, ne, cevap }) }); } catch (e) { }
  bildir(cevap ? 'Kaydedildi: ' + cevap : 'Tamam, işaretlendi ✓'); goster();
}

// ---------- veri ----------
async function yukle() {
  const [d, r, s] = await Promise.all([
    fetch('/api/durum').then(x => x.json()),
    fetch(`https://api.github.com/repos/${REPO}/actions/runs?per_page=40`).then(x => x.ok ? x.json() : {}).catch(() => ({})),
    fetch(`https://api.github.com/repos/${REPO}/releases`).then(x => x.ok ? x.json() : []).catch(() => [])
  ]);
  D.durum = d; D.kosular = r.workflow_runs || [];
  D.surumler = {}; for (const rel of s) { D.surumler[rel.tag_name] = {}; for (const a of rel.assets) D.surumler[rel.tag_name][a.name] = a; }
  if (D.ofis) D.ofis.guncelle(d.calisanlar, calisan => !!aktifIs(calisan), d.para.bu_ay_usd / d.para.hedef_usd);
}
const IS_ADI = { 'iso_uzun.yml': '1 saatlik video çiziyor', 'uzun.yml': '1 saatlik video çiziyor', 'render.yml': 'deneme videosu çiziyor', 'iso.yml': 'deneme videosu çiziyor', 'iso_short.yml': 'Short hazırlıyor', 'kucuk-resim.yml': 'kapak ve başlık hazırlıyor', 'oyun.yml': 'oyunu derleyip yüklüyor', 'bilim.yml': 'bilim bölümü hazırlıyor', 'veri.yml': 'YouTube verisini topluyor' };
function isAdi(r) { const f = (r.path || '').split('/').pop(); return IS_ADI[f] || 'iş yapıyor'; }
function isleri(c) { return D.kosular.filter(r => (c.akislar || []).some(a => r.path && r.path.endsWith(a))); }
function aktifIs(c) { return isleri(c).find(r => r.status !== 'completed'); }
function sonIs(c) { return isleri(c).find(r => r.status === 'completed'); }
function calisanDurumu(c) {
  const a = aktifIs(c), s = sonIs(c);
  if (a) return { renk: 'var(--sicak)', yazi: `Şu an ${isAdi(a)} (${sure(a.run_started_at || a.created_at)}dır)`, link: a.html_url };
  if (c.id === 'mudur') return { renk: 'var(--yesil)', yazi: 'Son güncelleme ' + once(D.durum.guncellendi) };
  if (s && s.conclusion === 'success') return { renk: 'var(--yesil)', yazi: `Boşta. Son işi sorunsuz bitti (${once(s.updated_at)}) ✓`, link: s.html_url };
  if (s) return { renk: 'var(--kirmizi)', yazi: `Son işi hata verdi (${once(s.updated_at)}). Müdür bakacak.`, link: s.html_url };
  return { renk: '#5a6080', yazi: 'Henüz işi yok, sırası gelince başlayacak.' };
}

// ---------- sayfalar ----------
const SAYFALAR = {
  '': sayfaOfis, deneyler: sayfaDeneyler, deney: sayfaDeney, videolar: sayfaVideolar, takvim: sayfaTakvim, gunluk: sayfaGunluk
};

function sendenListesi() {
  return (D.durum.senden || []).filter(s => !tamamMi(s.id));
}

function sayfaOfis() {
  const d = D.durum, senden = sendenListesi();
  const aktifler = d.calisanlar.map(c => [c, aktifIs(c)]).filter(x => x[1]);
  const gelecek = (d.takvim || []).filter(x => new Date(x.tarih + 'T23:59:59+03:00') >= Date.now()).slice(0, 3);
  const dusk = d.kanallar[0];
  return `
  <div class="sahne-kutu"><canvas id="ofis"></canvas><div class="ipucu">Bir çalışana tıkla: ne yaptığını söylesin</div><div id="balon" class="balon" hidden></div></div>
  <div class="izgara">
    <div class="kart senden ${senden.length ? 'var' : ''}">
      <p class="baslik">Senden istenen</p>
      ${senden.length ? senden.map(gorevKart).join('') : '<div class="tamam">✓ Şu an hiçbir şey yapman gerekmiyor.</div><p class="soluk kucuk">Bir iş çıkarsa burada görünür, yanında "Yaptım" düğmesi olur.</p>'}
    </div>
    <div class="kart">
      <p class="baslik">Şu an ne oluyor</p>
      <p style="margin-top:0">${esc(d.ozet)}</p>
      <ul class="temiz simdi">
        ${aktifler.length ? aktifler.map(([c, r]) => `<li><span class="isik" style="background:var(--sicak)"></span><b>${esc(c.ad)}</b> ${isAdi(r)} <span class="soluk">(${sure(r.run_started_at || r.created_at)}dır)</span></li>`).join('') : '<li class="soluk">Şu an bulutta çalışan iş yok.</li>'}
      </ul>
      ${gelecek.length ? `<p class="baslik" style="margin-top:16px">Yaklaşanlar</p><ul class="temiz">${gelecek.map(x => `<li class="kucuk"><b style="color:var(--sicak)">${tarih(x.tarih + 'T12:00:00+03:00', false).split(' ').slice(0, 2).join(' ')}</b> · ${esc(x.ne)}</li>`).join('')}</ul>` : ''}
    </div>
    <div class="kart">
      <p class="baslik">Hedef</p>
      <div class="satir"><span>Bu ay gelir</span><span class="sayi">$${d.para.bu_ay_usd}</span></div>
      <div class="cubuk"><i style="width:${Math.min(100, 100 * d.para.bu_ay_usd / d.para.hedef_usd)}%"></i></div>
      <div class="soluk kucuk">Hedef $${d.para.hedef_usd}/ay. ${esc(d.para.not)}</div>
      <div style="margin-top:14px" class="satir kucuk"><span>Dusk Atlas abone</span><b>${dusk.abone ?? '?'} / 1000</b></div>
      <div class="cubuk"><i style="width:${Math.min(100, (dusk.abone || 0) / 10)}%"></i></div>
      <div class="satir kucuk"><span>İzlenme saati</span><b>${dusk.saat ?? '?'} / 4000</b></div>
      <div class="cubuk"><i style="width:${Math.min(100, (dusk.saat || 0) / 40)}%"></i></div>
    </div>
  </div>
  <div class="kart" style="margin-top:16px">
    <p class="baslik">Ekip</p>
    <div class="ekip">${d.calisanlar.map(c => { const s = calisanDurumu(c); return `<div class="uye"><canvas data-portre="${c.id}"></canvas><div><b>${esc(c.ad)}${c.kim ? ' <span class="soluk kucuk">(' + esc(c.kim) + ')</span>' : ''}</b><div class="soluk kucuk">${esc(c.is)}</div><div class="kucuk"><span class="isik" style="background:${s.renk}"></span>${s.link ? `<a href="${s.link}" target="_blank">${esc(s.yazi)}</a>` : esc(s.yazi)}</div></div></div>`; }).join('')}</div>
  </div>`;
}
function gorevKart(s) {
  return `<div class="gorev"><b>${esc(s.baslik)}</b>${s.ne_zaman ? `<span class="ne-zaman">${esc(s.ne_zaman)}</span>` : ''}<p class="kucuk soluk" style="margin:6px 0 10px">${esc(s.nasil || '')}</p>
    <div class="dugmeler">${s.secenekler ? s.secenekler.map(o => `<button class="dugme ${o === s.secenekler[0] ? 'ana' : ''}" data-tamam="${esc(s.id)}" data-ne="${esc(s.baslik)}" data-cevap="${esc(o)}">${esc(o)}</button>`).join('') : `<button class="dugme ana" data-tamam="${esc(s.id)}" data-ne="${esc(s.baslik)}">Yaptım ✓</button>`}</div></div>`;
}
function ofisBaslat() {
  const cv = $('#ofis'); if (!cv) return;
  const balon = $('#balon'); let secili = null;
  D.ofis = new Ofis(cv, {
    secildi: k => { secili = k; balon.hidden = !k; if (k) { const s = calisanDurumu(k.c); balon.innerHTML = `<b>${esc(k.c.ad)}</b>${esc(k.c.is)}<br><span style="color:#555">${esc(s.yazi)}</span>`; } },
    cizildi: (kisiler, W, H) => { if (!secili) return; const r = cv.getBoundingClientRect(), k = kisiler.find(x => x.id === secili.id); if (!k) return; balon.style.left = (k.x / W * r.width) + 'px'; balon.style.top = ((k.y - 20) / H * r.height) + 'px'; }
  });
  D.ofis.guncelle(D.durum.calisanlar, c => !!aktifIs(c), D.durum.para.bu_ay_usd / D.durum.para.hedef_usd);
  document.querySelectorAll('[data-portre]').forEach(c => Ofis.portre(c, D.durum.calisanlar.find(x => x.id === c.dataset.portre)));
}

function sayfaDeneyler() {
  const grup = {}; for (const x of D.durum.deneyler) (grup[x.durum] = grup[x.durum] || []).push(x);
  return `<h1>Deneyler</h1><p class="alt">Hangisinin tutacağını bilmiyoruz; hepsini küçük deniyoruz, tutanı büyütüyoruz. Her birinin bir karar tarihi var.</p>` +
    Object.keys(DURUMLAR).filter(k => grup[k]).map(k => `<div class="grup-baslik">${DURUMLAR[k]} (${grup[k].length})</div><div class="izgara3">${grup[k].map(x => `
      <a class="deney" href="#/deney/${x.id}"><span class="etiket d-${x.durum}">${DURUMLAR[x.durum]}</span>
      <h3>${esc(x.ad)}</h3><div class="soluk kucuk">${esc(x.kisa)}</div>
      <div class="cubuk"><i style="width:${x.ilerleme}%"></i></div>
      <div class="kucuk soluk">${esc(x.nerede)}${x.karar && x.karar !== '—' ? ' · karar: ' + esc(x.karar) : ''}</div></a>`).join('')}</div>`).join('');
}
function sayfaDeney(id) {
  const x = D.durum.deneyler.find(d => d.id === id);
  if (!x) return '<p>Bulunamadı.</p>';
  return `<a class="geri" href="#/deneyler">← Deneyler</a>
    <h1>${esc(x.ad)}</h1><p class="alt"><span class="etiket d-${x.durum}">${DURUMLAR[x.durum]}</span> ${esc(x.kisa)}</p>
    <div class="izgara">
      <div class="kart"><p class="baslik">Neden deniyoruz</p><p style="margin:0">${esc(x.neden)}</p>
        <dl class="bilgi" style="margin-top:16px"><dt>Nerede</dt><dd>${esc(x.nerede)}</dd><dt>Neye bakacağız</dt><dd>${esc(x.olcu)}</dd><dt>Karar tarihi</dt><dd>${esc(x.karar)}</dd><dt>İlerleme</dt><dd><div class="cubuk"><i style="width:${x.ilerleme}%"></i></div></dd></dl></div>
      <div class="kart"><p class="baslik">Adımlar</p>${(x.adimlar || []).length ? x.adimlar.map(a => `<div class="adim"><span class="kutucuk ${a.tamam ? 'ok' : ''}">${a.tamam ? '✓' : ''}</span><span ${a.tamam ? 'class="soluk"' : ''}>${esc(a.ne)}</span></div>`).join('') : '<p class="soluk">Henüz adım yok.</p>'}</div>
    </div>`;
}

function sayfaVideolar() {
  const v = D.durum.videolar.map(x => ({ ...x, durum: x.durum === 'yukle' && tamamMi('video-' + x.kod) ? 'yuklendi' : x.durum }));
  const bekleyen = v.filter(x => x.durum === 'yukle'), planli = v.filter(x => x.durum === 'planlandi'), biten = v.filter(x => x.durum === 'yuklendi' || x.durum === 'yayinda');
  return `<h1>Videolar</h1><p class="alt">Yüklemen gereken video olunca burada görünür: indir, başlığı kopyala, yükle, "Yükledim"e bas.</p>
    ${bekleyen.length ? `<div class="izgara3">${bekleyen.map(videoKart).join('')}</div>` : '<div class="kart"><div class="tamam">✓ Yüklenecek video yok.</div><p class="soluk kucuk" style="margin-bottom:0">Yeni video hazır olunca burada çıkar ve "Senden istenen" kutusuna düşer.</p></div>'}
    ${planli.length ? `<div class="grup-baslik">YouTube'da planlı, kendiliğinden yayına girecek</div><div class="izgara3">${planli.map(videoKart).join('')}</div>` : ''}
    ${biten.length ? `<details><summary>Yüklenenler (${biten.length})</summary><div class="izgara3">${biten.map(videoKart).join('')}</div></details>` : ''}`;
}
const DURUM_YAZI = { yukle: 'YÜKLENECEK', planlandi: 'Planlandı', yuklendi: 'Yüklendi ✓', yayinda: 'Yayında ✓' };
function videoKart(v) {
  const rel = D.surumler[v.release] || {}, mp4 = rel[v.mp4], jpg = v.jpg && rel[v.jpg];
  const mb = mp4 ? (mp4.size > 1073741824 ? (mp4.size / 1073741824).toFixed(1) + ' GB' : Math.round(mp4.size / 1048576) + ' MB') : '';
  return `<div class="video"><div class="resim" ${jpg ? `style="background-image:url('${jpg.browser_download_url}')"` : ''}>${jpg ? '' : esc(v.tur)}</div>
    <div class="ic"><div><span class="etiket v-${v.durum}">${DURUM_YAZI[v.durum] || v.durum}</span> <span class="soluk kucuk">${esc(v.kanal)} · ${esc(v.tur)}</span></div>
    <h3>${esc(v.ad)}</h3><div class="kucuk">${v.durum === 'yayinda' || v.durum === 'yuklendi' ? 'Yayın: ' : 'Yayın zamanı: <b style="color:var(--sicak)">'}${tarih(v.yayin)}${v.durum === 'yayinda' || v.durum === 'yuklendi' ? '' : '</b>'}</div>
    ${v.durum === 'yukle' ? `<div class="dugmeler">${mp4 ? `<a class="dugme ana" href="${mp4.browser_download_url}">İndir (${mb})</a>` : ''}
      ${['Başlık', 'Açıklama', 'Etiketler', 'TR başlık', 'TR açıklama'].map(t => `<button class="dugme" data-kopya="${v.kod}" data-alan="${t}">${t}</button>`).join('')}
      <button class="dugme" data-tamam="video-${v.kod}" data-ne="${esc(v.ad)} yüklendi">Yükledim ✓</button></div>` : ''}
    </div></div>`;
}

function sayfaTakvim() {
  return `<h1>Takvim</h1><p class="alt">Ne zaman ne olacak. "Sen" yazanlar senin yapacağın işler; günü gelince "Senden istenen"e düşer.</p><div class="kart">` +
    (D.durum.takvim || []).map(x => { const gecti = new Date(x.tarih + 'T23:59:59+03:00') < Date.now(); return `<div class="gun ${gecti ? 'gecti' : ''}"><span class="t">${tarih(x.tarih + 'T12:00:00+03:00', false)}</span><span>${esc(x.ne)} <span class="soluk">· ${esc(x.kim)}</span></span></div>`; }).join('') + '</div>';
}
function sayfaGunluk() {
  const sen = Object.entries(yerel).map(([id, v]) => ({ zaman: v.zaman, kim: 'Sen', ne: v.ne + (v.cevap ? ': ' + v.cevap : ' ✓') }));
  const hepsi = [...sen, ...(D.durum.gunluk || [])].sort((a, b) => new Date(b.zaman) - new Date(a.zaman));
  return `<h1>Günlük</h1><p class="alt">Kim ne yaptı, en yeni üstte.</p><div class="kart">` +
    hepsi.map(g => `<div class="gun"><span class="t kucuk">${once(g.zaman)}</span><span><b>${esc(g.kim)}:</b> ${esc(g.ne)}</span></div>`).join('') + '</div>';
}

// ---------- metin kopyalama ----------
const metinler = {};
async function metinGetir(v) {
  if (metinler[v.kod]) return metinler[v.kod];
  const a = (D.surumler[v.release] || {})[v.txt]; if (!a) return {};
  const t = await fetch('/api/txt?u=' + encodeURIComponent(a.browser_download_url)).then(x => x.text());
  const m = {};
  if (t.includes('=== ')) {
    const p = t.split(/^=== (.+?) ===\s*$/m);
    for (let i = 1; i < p.length; i += 2) {
      const ad = p[i].toUpperCase(), ic = p[i + 1].trim();
      if (ad.startsWith('TITLE')) m['Başlık'] = ic; else if (ad.startsWith('DESCRIPTION')) m['Açıklama'] = ic;
      else if (ad.startsWith('TAGS')) m['Etiketler'] = ic; else if (ad.startsWith('BAŞLIK')) m['TR başlık'] = ic;
      else if (ad.startsWith('AÇIKLAMA')) m['TR açıklama'] = ic;
    }
  } else { const s = t.trim().split('\n'); m['Başlık'] = s[0].trim(); m['Açıklama'] = s.slice(1).join('\n').trim(); }
  return metinler[v.kod] = m;
}
document.addEventListener('click', async e => {
  const b = e.target.closest('button'); if (!b) return;
  if (b.dataset.kopya) {
    const v = D.durum.videolar.find(x => x.kod === b.dataset.kopya), t = (await metinGetir(v))[b.dataset.alan];
    if (!t) return bildir('Bu videoda o metin yok');
    await navigator.clipboard.writeText(t); bildir(b.dataset.alan + ' kopyalandı');
  }
  if (b.dataset.tamam) tamamla(b.dataset.tamam, b.dataset.ne, b.dataset.cevap);
});

// ---------- yönlendirme ----------
function goster() {
  if (!D.durum) return;
  const [ad, arg] = location.hash.replace(/^#\/?/, '').split('/');
  const f = SAYFALAR[ad] || sayfaOfis;
  D.ofis = null;
  $('#sayfa').innerHTML = f(arg);
  document.querySelectorAll('#menu a').forEach(a => a.classList.toggle('secili', a.getAttribute('href') === '#/' + (ad === 'deney' ? 'deneyler' : ad)));
  if (f === sayfaOfis) ofisBaslat();
  window.scrollTo(0, 0);
}
window.addEventListener('hashchange', goster);
yukle().then(goster).catch(e => { $('#sayfa').innerHTML = '<p>Yüklenemedi: ' + esc(e.message) + '</p>'; });
setInterval(yukle, 5 * 60 * 1000);
