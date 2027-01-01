// Para Ofisi — Ana sayfa / Nur Gecesi (YouTube, Instagram, Planlar) / projeler
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const TZ = 'Europe/Istanbul';
const gunKey = d => d.toLocaleDateString('sv-SE', { timeZone: TZ });               // 2026-12-24
const trT = s => new Date(s.length <= 16 ? s + ':00+03:00' : s);                     // plan zamanı (TR) → Date
const saat = d => d.toLocaleTimeString('tr-TR', { timeZone: TZ, hour: '2-digit', minute: '2-digit' });
const gunAd = d => d.toLocaleDateString('tr-TR', { timeZone: TZ, day: 'numeric', month: 'long', weekday: 'long' });
const kisaGun = d => d.toLocaleDateString('tr-TR', { timeZone: TZ, day: 'numeric', month: 'short' });
const haftaGunu = d => d.toLocaleDateString('tr-TR', { timeZone: TZ, weekday: 'long' });
const n = v => v == null ? '–' : v >= 1000 ? (v / 1000).toFixed(1).replace('.0', '') + 'B' : String(v);
const IG_TUR = { reels: 'Reels', gorsel: 'Görsel', kaydirmali: 'Dua kartı', hikaye: 'Hikâye' };
const IG_DURUM = { bekliyor: ['Hazır, zamanlandı', 'mavi'], isleniyor: ['Paylaşılıyor…', 'altin'], cocuk: ['Hazırlanıyor…', 'altin'], yayinda: ['Yayında ✓', 'yesil'], hata: ['Hata', 'kirmizi'], harici: ['Planlı (Meta)', 'mavi'] };

// Instagram yayın planı: Reels her gün (saat günden güne değişir), dua kartı Pzt/Çar/Cum 13:00
const REELS_SAAT = ['18:00', '19:30', '21:00', '20:00', '18:30', '20:30', '19:00'];
function slotlar(gk) {
  const d = new Date(gk + 'T12:00:00+03:00'), gs = Math.floor(+d / 864e5), hg = d.getUTCDay();
  const l = [{ tur: 'reels', saat: REELS_SAAT[gs % 7] }];
  if ([1, 3, 5].includes(hg)) l.push({ tur: 'kaydirmali', saat: '13:00' });
  return l.sort((a, b) => a.saat.localeCompare(b.saat));
}

let V = null, YT = null, ytFiltre = 'bekleyen', KLASOR = null;
// Bilgisayardaki D:\NurGecesi klasörü (File System Access API, tutamak IndexedDB'de saklanır)
const idb = (m, v) => new Promise((ok, no) => { const r = indexedDB.open('nurgecesi', 1); r.onupgradeneeded = () => r.result.createObjectStore('k');
  r.onsuccess = () => { const t = r.result.transaction('k', m ? 'readwrite' : 'readonly').objectStore('k'); const q = m ? t.put(v, 'klasor') : t.get('klasor'); q.onsuccess = () => ok(q.result); q.onerror = no; }; r.onerror = no; });
async function klasorIzin(sor) { if (!KLASOR) return false; const o = { mode: 'readwrite' }; if (await KLASOR.queryPermission(o) === 'granted') return true; return sor ? (await KLASOR.requestPermission(o)) === 'granted' : false; }
async function klasordenSil(v) {
  if (!KLASOR || !await klasorIzin(true)) return 0;
  const taban = v.dosya.replace(/\.mp4$/, ''); let n = 0;
  for (const [alt, ad] of [['videolar', v.dosya], ['gorseller', taban + '.jpg'], ['metinler', taban + '.txt']]) {
    try { await (await KLASOR.getDirectoryHandle(alt)).removeEntry(ad); n++; } catch (e) {}
  }
  return n;
}
function klasorDurum() { const b = $('#klasor-bagla'); if (!b) return; b.textContent = KLASOR ? '📁 Klasör bağlı: ' + KLASOR.name : '📁 D:\\NurGecesi klasörünü bağla'; b.classList.toggle('ok', !!KLASOR); }
function bildir(m) { const b = $('#bildirim'); b.textContent = m; b.classList.add('acik'); clearTimeout(b._t); b._t = setTimeout(() => b.classList.remove('acik'), 2400); }
async function post(yol, veri) {
  const r = await fetch(yol, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(veri) });
  const j = await r.json().catch(() => ({})); if (!r.ok) throw new Error(j.hata || 'Hata'); return j;
}
const yuklendiMi = v => V.yuklendi[v.id] ?? v.varsayilan;
const tumVideolar = () => [...YT.uzun.map(v => ({ ...v, tip: 'Uzun video' })), ...YT.shorts.map(v => ({ ...v, tip: 'Short' }))].sort((a, b) => a.zaman.localeCompare(b.zaman));
function kalan(d) {
  const g = Math.round((new Date(gunKey(d)) - new Date(gunKey(new Date()))) / 864e5);
  if (g < 0) return ['geçti', 'acil']; if (g === 0) return ['bugün', 'acil']; if (g === 1) return ['yarın', 'yakin']; if (g <= 3) return [g + ' gün', 'yakin']; return [g + ' gün', ''];
}

// ---------- BUGÜN ----------
function senin() {
  const isler = [];
  for (const v of tumVideolar()) {
    if (yuklendiMi(v) || !v.klasorde) continue;
    const d = trT(v.zaman);
    isler.push({ d, html: `<img src="${esc(v.kapak || '')}" alt=""><div class="ic"><b>YouTube'a yükle: ${esc(v.no)} · ${esc(v.kisa)}</b>
      <span>${gunAd(d)} ${saat(d)}'e planla · ${v.tip}</span>
      <div class="eylem"><button class="btn kucuk" data-git="youtube">Metinleri aç</button><button class="btn kucuk ana" data-yt="${esc(v.id)}">Yükledim ✓</button></div></div>` });
  }
  for (const g of V.nur.senden || []) if (!V.tamamlar[g.id]) isler.push({ d: g.zaman ? trT(g.zaman) : new Date(), html: `<div class="ic"><b>${esc(g.baslik)}</b><span>${esc(g.detay || '')}</span><div class="eylem"><button class="btn kucuk ana" data-tamam="${esc(g.id)}">Yaptım ✓</button></div></div>` });
  isler.sort((a, b) => a.d - b.d);
  $('#senin').innerHTML = isler.length ? isler.slice(0, 6).map(i => { const [t, c] = kalan(i.d); return `<div class="is">${i.html}<span class="son-gun ${c}">${t}</span></div>`; }).join('')
    + (isler.length > 6 ? `<div class="bos">+${isler.length - 6} iş daha (YouTube sekmesinde)</div>` : '')
    : '<div class="bos ok">✓ Şu an senin yapman gereken bir şey yok.</div>';
  $('#senin-kutu').hidden = !isler.length;
  return isler.length;
}

function claudeIsleri() {
  const l = [], bugun = new Date();
  const bosReels = [], bosKart = [];
  for (let i = 0; i < 7; i++) {
    const gk = gunKey(new Date(+bugun + i * 864e5));
    for (const s of slotlar(gk)) if (new Date(gk + 'T' + s.saat + ':00+03:00') > bugun && !V.sira.some(g => !fbMi(g) && !digerMi(g) && g.tur === s.tur && gunKey(new Date(g.zaman)) === gk)) (s.tur === 'reels' ? bosReels : bosKart).push(gk);
  }
  const tarihler = a => a.map(g => kisaGun(new Date(g + 'T12:00:00+03:00'))).join(', ');
  if (bosReels.length) l.push({ d: new Date(bosReels[0] + 'T18:00:00+03:00'), b: `Instagram Reels hazırla (${bosReels.length} gün boş)`, s: tarihler(bosReels), p: `Reels hazırla: ${tarihler(bosReels)}` });
  if (bosKart.length) l.push({ d: new Date(bosKart[0] + 'T13:00:00+03:00'), b: `Müzikli dua kartı hazırla (${bosKart.length} adet)`, s: tarihler(bosKart), p: `Kaydırmalı dua kartı hazırla: ${tarihler(bosKart)}` });
  for (const e of YT.eksik_shorts) { const d = trT(e.zaman); if (d - bugun < 12 * 864e5) l.push({ d, b: `YouTube Short ${e.no} hazırla`, s: `${e.kaynak} videosundan · ${gunAd(d)} 19:00`, p: `Short ${e.no} (${e.kaynak}) hazırla` }); }
  // YouTube plan pisti: son planlı uzun videoya 14 günden az kaldıysa yeni videolar (+ Shorts) hazırlanmalı
  const sonUzun = YT.uzun.map(v => trT(v.zaman)).sort((a, b) => b - a)[0];
  if (sonUzun && sonUzun - bugun < 14 * 864e5) l.push({ d: new Date(+sonUzun - 7 * 864e5), b: 'Yeni YouTube videoları + Shorts hazırla', s: `Plan ${gunAd(sonUzun)} tarihinde bitiyor`, p: `YouTube planı ${kisaGun(sonUzun)}'de bitiyor: sonraki 2 haftanın uzun videolarını ve Shorts'larını hazırla, klasöre indir` });
  for (const g of V.nur.claude || []) if (!V.tamamlar[g.id]) l.push({ d: new Date(+bugun + 30 * 864e5), b: g.baslik, s: g.detay || '', p: g.baslik });
  for (const pr of V.projeler || []) for (const a of pr.adimlar || []) if (['sirada', 'hazirlaniyor'].includes(a.durum))
    l.push({ d: new Date(+bugun + (31 + (pr.oncelik || 9)) * 864e5), b: `${pr.ikon || ''} ${pr.ad}: ${a.baslik}`, s: a.detay || '', p: `${pr.ad}: ${a.baslik}` });
  for (const g of V.sira) if (g.durum === 'hata') l.unshift({ d: bugun, b: `Instagram hatası: ${g.baslik}`, s: g.hata, p: `Instagram gönderisi hata verdi: ${g.baslik} (${g.hata})` });
  l.sort((a, b) => a.d - b.d);
  return l;
}
function benim() {
  const l = claudeIsleri();
  $('#benim').innerHTML = l.length ? l.slice(0, 8).map(i => { const [t, c] = kalan(i.d); return `<div class="is"><div class="ic"><b>${esc(i.b)}</b><span>${esc(i.s)}</span></div>${i.d - Date.now() < 25 * 864e5 ? `<span class="son-gun ${c}">${t}</span>` : ''}</div>`; }).join('') + (l.length > 8 ? `<div class="bos">+${l.length - 8} iş daha (proje sayfalarında)</div>` : '')
    : '<div class="bos ok">✓ Hazırlanacak bir şey yok, her şey kuyrukta.</div>';
  $('#hatirlat').style.display = l.length ? '' : 'none';
  $('#hatirlat').dataset.metin = 'Kanka panelde senin işlerin var, hepsini yap:\n' + l.map(i => '- ' + i.p).join('\n');
  return l.length;
}

// ---------- KOMUTA MERKEZİ ----------
// YouTube 1 Şubat 2027'den sonra başvurana 8.000 saat istiyor (support.google.com/youtube/answer/12843009)
const SAAT_HEDEF = () => Date.now() < Date.parse('2027-02-01T00:00:00+03:00') ? 4000 : 8000;
const KANALLAR = [['cf', 'p-cocuk-dizi', '🐌'], ['cfe', 'p-cocuk-dizi-en', '🐌'], ['ng', 'youtube', '☾'], ['dv', 'p-dort-vida', '❓'], ['en', 'p-ng-en', '🌙'], ['da', 'p-dusk', '🌆'], ['ase', 'p-asecko', '🎬'], ['bk', 'p-bakakaldin', '👀']];
const PLT = { cf: 'Çizgi Film TR', cfe: 'Çizgi Film EN', ng: 'Nur Gecesi', en: 'Noor at Night', da: 'Dusk Atlas', dv: 'Anneyim, Soruyorum', ase: 'Asecko Studio', bk: 'Bakakaldın', ig: '@nur_gecesi', fb: 'Facebook', ati: '@atigamestudio', as: '@anneyim.soruyorum' };
const CZ = d => esc(V?.cizgiAd?.[d] || 'Çizgi Film');  // dizinin adı açık depoda yazmaz, KV 'cizgi:ad'dan gelir
let takvimSuz = 'hepsi';
function olaylar() {
  const ol = [];
  for (const [k] of KANALLAR) for (const x of YSK[k]?.videolar || []) if (x.planli || (x.durum ?? 'public') === 'public') ol.push({ d: new Date(x.tarih), p: k, tur: kisaMi(x) ? 'Short' : 'Uzun', ad: (x.baslik || '').replace(/ ?#shorts/i, ''), s: x.planli ? ['Planlı', 'mavi'] : ['Yayında ✓', 'yesil'], link: x.planli ? `https://studio.youtube.com/video/${x.id}/edit` : `https://www.youtube.com/watch?v=${x.id}` });
  for (const g of V.sira) ol.push({ d: new Date(g.zaman), p: fbMi(g) ? 'fb' : digerMi(g) ? g.hesap : 'ig', tur: IG_TUR[g.tur] || '', ad: temizAd(g), s: IG_DURUM[g.durum] || IG_DURUM.bekliyor, link: g.link });
  return ol.sort((a, b) => a.d - b.d);
}
const olaySatir = o => `<div class="olay"><span class="saat kisa">${saat(o.d)}</span><span class="rozet r-${o.p}">${PLT[o.p]}</span><span class="tur-k">${esc(o.tur)}</span><span class="yazi">${o.link ? `<a href="${esc(o.link)}" target="_blank" rel="noopener">${esc(o.ad)}</a>` : esc(o.ad)}</span><span class="durum d-${o.s[1]}">${o.s[0]}</span></div>`;
function komuta() {
  const ol = olaylar(), simdi = Date.now(), bu = gunKey(new Date()), ya = gunKey(new Date(simdi + 864e5));
  const ig = V.istat?.hesap, fb = V.fb?.hesap || {};
  const sonraki = p => { const o = ol.find(x => x.p === p && +x.d > simdi); return o ? `Sıradaki: ${kisaGun(o.d)} ${saat(o.d)}` : 'Planlı paylaşım yok'; };
  const bitis = p => { const l = ol.filter(x => x.p === p && +x.d > simdi); return l.length; };
  const kart = (p, git, ikon, sayilar, cubuk, ad) => `<button class="kanal k-${p}" data-git="${git}"><span class="k-ad">${ikon} ${ad || PLT[p]}</span><span class="k-sayi">${sayilar.map(([a, b]) => `<span><b>${a}</b>${b}</span>`).join('')}</span>${cubuk || ''}<span class="k-alt">${sonraki(p)} · ${bitis(p)} planlı</span></button>`;
  let saatT = 0;
  const yk = Object.fromEntries(KANALLAR.map(([k, git, ikon]) => { const Y = YSK[k], R = Y?.resmi && !Y.resmi.hata ? Y.resmi : null, v = (Y?.videolar || []).filter(x => !x.planli && (x.durum ?? 'public') === 'public');
    const h = !R ? null : k === 'dv' ? Math.round(v.reduce((a, x) => a + (x.dakika || 0), 0) / 6) / 10 : R.yil.saat, H = SAAT_HEDEF(); saatT += h || 0;
    const son7 = v.filter(x => simdi - new Date(x.tarih) < 7 * 864e5).reduce((a, x) => a + x.izlenme, 0);
    return [k, kart(k, git, '<i class="nokta yt"></i>', [[Y ? sayi(Y.abone) : '…', 'abone'], [Y ? sayi(son7) : '…', 'yeni izlenme (7 gün)'], [h == null ? '–' : sayi(Math.round(h)), 'izlenme saati']],
      `<span class="hedef"><i style="width:${Math.min(100, (Y?.abone || 0) / 10)}%"></i></span><span class="hedef-y">abone ${sayi(Y?.abone ?? 0)} / 1.000</span><span class="hedef saat-h"><i style="width:${Math.min(100, 100 * (h || 0) / H)}%"></i></span><span class="hedef-y">saat ${sayi(Math.round(h ?? 0))} / ${sayi(H)}</span>`, { cf: 'YouTube Türkçe', cfe: 'YouTube İngilizce' }[k] || 'YouTube')]; }));
  const m = V.istat?.medya || [];
  const ati = V.istatAti?.hesap, ma = V.istatAti?.medya || [], IGI = '<i class="nokta ig"></i>', top = (l, f) => n(l.reduce((a, x) => a + (f(x) || 0), 0));
  const nurIg = kart('ig', 'instagram', IGI, [[n(ig?.followers_count), 'takipçi'], [top(m, x => x.izlenme), 'izlenme'], [n(ig?.media_count), 'gönderi']], '', '@nur_gecesi');
  const nurFb = kart('fb', 'p-facebook', '<i class="nokta fb"></i>', [[n(fb.takipci), 'takipçi'], [n(V.fb?.ins28?.page_media_view), 'görüntülenme (28 gün)'], [n((V.fb?.gonderi || []).length), 'gönderi']], '', 'Facebook');
  const atiIg = kart('ati', 'p-asecko-ig', IGI, [[n(ati?.followers_count), 'takipçi'], ma.some(x => x.izlenme != null) ? [top(ma, x => x.izlenme), 'izlenme'] : [top(ma, x => x.begeni), 'beğeni'], [n(ati?.media_count), 'gönderi']], '', '@atigamestudio');
  const ah = V.istatAs?.hesap, mh = V.istatAs?.medya || [], asIg = kart('as', 'p-dort-vida-ig', IGI, [[n(ah?.followers_count), 'takipçi'], [top(mh, x => x.izlenme), 'izlenme'], [n(ah?.media_count), 'gönderi']], '', '@anneyim.soruyorum');
  const marka = (ikon, ad, alt, ic) => `<div class="marka-grup"><h3>${ikon} ${ad} <small>${alt}</small></h3><div class="kanallar">${ic}</div></div>`;
  $('#kanallar').innerHTML = marka('🐌', CZ('tr'), 'okul öncesi 3D dizi, Türkçe ve İngilizce', yk.cf + yk.cfe) + marka('☾', 'Nur Gecesi', 'YouTube, Instagram, Facebook', yk.ng + nurIg + nurFb) + marka('❓', 'Anneyim, Soruyorum', 'anneler ve anne adayları; YouTube, Instagram', yk.dv + asIg) + marka('🎬', 'Asecko Studio', 'YouTube, Instagram', yk.ase + atiIg)
    + `<div class="marka-sira">${marka('🌙', 'Noor at Night', 'İngilizce', yk.en)}${marka('🌆', 'Dusk Atlas', 'uyku ve odak', yk.da)}${marka('👀', 'Bakakaldın', 'Türkçe, deney alanı', yk.bk)}</div>`;
  const S = V.shopier, para = S && !S.hata ? S.ciro || 0 : 0;
  $('#para').innerHTML = `<div><b>${sayi(para)} TL</b><span>ürün satışı (toplam)</span></div><div><b>$0</b><span>YouTube geliri (henüz açılmadı)</span></div><div><b>$1.000 / ay</b><span>hedef</span></div>
    <p>YouTube reklam geliri için bir kanalda 1.000 abone ve ${sayi(SAAT_HEDEF())} saat uzun video izlenmesi gerekiyor. 1 Şubat'tan sonra başvurana 8.000 saat istenecek.</p>`;
  const g = k => ol.filter(o => gunKey(o.d) === k);
  $('#yakin').innerHTML = [['Bugün', bu], ['Yarın', ya]].map(([a, k]) => `<div class="gun-bas">${a} <small>${g(k).length} paylaşım</small></div>${g(k).map(olaySatir).join('') || '<div class="bos">Paylaşım yok.</div>'}`).join('');
  // takvim sayfası: bugünden 21 gün
  const gunler = []; for (let i = 0; i < 21; i++) { const d = new Date(simdi + i * 864e5), k = gunKey(d), l = g(k).filter(o => takvimSuz === 'hepsi' || o.p === takvimSuz); if (l.length || takvimSuz === 'hepsi') gunler.push(`<div class="gun-bas">${i === 0 ? 'Bugün · ' : i === 1 ? 'Yarın · ' : ''}${gunAd(d)} <small>${l.length}</small></div>${l.map(olaySatir).join('') || '<div class="bos">Boş gün</div>'}`); }
  $('#takvim-liste').innerHTML = gunler.join('') || '<div class="bos">Bu kanalda planlı paylaşım yok.</div>';
  $('#takvim-suz').innerHTML = [['hepsi', 'Hepsi'], ...Object.entries(PLT)].map(([k, a]) => `<button data-suz="${k}" class="${k === takvimSuz ? 'aktif' : ''}">${a}</button>`).join('');
}

// ---------- YOUTUBE ----------
function youtube() {
  const hepsi = tumVideolar(), bek = hepsi.filter(v => !yuklendiMi(v)), yuk = hepsi.filter(yuklendiMi);
  $('#n-bekleyen').textContent = bek.length; $('#n-yuklenen').textContent = yuk.length;
  const kart = (v, i) => { const d = trT(v.zaman);
    return `<div class="yt-kart ${ytFiltre === 'bekleyen' && i === 0 ? 'sonraki' : ''}">
      ${v.kapak ? `<img loading="lazy" src="${esc(v.kapak)}" alt="">` : '<div class="yer"></div>'}
      <div><div class="no">${esc(v.no)} · ${v.tip}${ytFiltre === 'bekleyen' && i === 0 ? '<span class="etiket-sonraki">SIRADAKİ</span>' : ''}</div>
        <h4>${esc(v.kisa)}</h4>
        <div class="ne-zaman">📅 ${gunAd(d)} · ${saat(d)}</div>
        <div class="dosya">📁 ${esc(v.dosya)}${v.klasorde ? '' : ' <i>(klasörde yok)</i>'}${v.indir ? ` · <a href="${esc(v.indir)}" download>⬇ Videoyu indir</a>` : ''}${v.kapak_indir ? ` · <a href="${esc(v.kapak_indir)}" download>⬇ Kapak</a>` : ''}</div>
        ${v.ilgili ? `<div class="ilgili">🔗 İlgili video olarak bağla: ${esc(v.ilgili)}</div>` : ''}
        <div class="kopyalar">
          <button class="btn kucuk" data-kopya="baslik" data-id="${esc(v.id)}">Başlığı kopyala</button>
          <button class="btn kucuk" data-kopya="aciklama" data-id="${esc(v.id)}">Açıklamayı kopyala</button>
          <button class="btn kucuk" data-kopya="etiket" data-id="${esc(v.id)}">Etiketleri kopyala</button>
          ${yuklendiMi(v) ? `<button class="btn kucuk ok" data-yt-geri="${esc(v.id)}">Yüklendi ✓ (geri al)</button>
            ${localStorage.getItem('silindi:' + v.id) || !v.klasorde ? '<span class="durum d-soluk">klasörde yok</span>' : `<button class="btn kucuk" data-sil="${esc(v.id)}">🗑 Klasörden sil</button>`}` : `<button class="btn kucuk ana" data-yt="${esc(v.id)}">Yükledim ✓</button>`}
        </div>
        <details><summary>Başlık ve açıklamayı göster</summary><pre>${esc(v.baslik)}\n\n${esc(v.aciklama)}</pre></details>
      </div></div>`; };
  const l = ytFiltre === 'bekleyen' ? bek : yuk.reverse();
  let h = l.length ? l.map(kart).join('') : `<div class="bos ok">${ytFiltre === 'bekleyen' ? '✓ Yüklenecek video kalmadı.' : 'Henüz yok.'}</div>`;
  if (ytFiltre === 'bekleyen' && YT.eksik_shorts.length)
    h += `<div class="alt-bas">Bulutta hazırlanıyor — hazır olunca Claude klasöre indirir ve buraya gelir</div>` + YT.eksik_shorts.map(e => `<div class="olay"><span class="saat">${kisaGun(trT(e.zaman))} 19:00</span><span class="rozet r-yt">Short ${e.no}</span><span class="yazi">${esc(e.kaynak)}</span><span class="durum d-altin">hazırlanıyor</span></div>`).join('');
  $('#yt-liste').innerHTML = h;
}

let YS = null;
const yuzde = (a, b) => b ? (100 * a / b).toFixed(1).replace('.0', '') + '%' : '–';
const ort = (l, f) => l.length ? Math.round(l.reduce((a, x) => a + f(x), 0) / l.length) : null;
function sirali(baslik, l, f, etiket, satir) {
  const s = [...l].sort((a, b) => f(b) - f(a)).slice(0, 5);
  return `<div class="analiz-kutu"><h4>${baslik}</h4>${s.length ? `<ol>${s.map(x => `<li>${satir(x)}<b>${etiket(x)}</b></li>`).join('')}</ol>` : '<p class="soluk">Veri yok</p>'}</div>`;
}
const sn = d => { const m = /PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/.exec(d || '') || []; return (+m[1] || 0) * 3600 + (+m[2] || 0) * 60 + (+m[3] || 0); };
const kisaMi = x => x.sure ? sn(x.sure) <= 180 : /#shorts/i.test(x.baslik);
function ytAnaliz(v, YS) {
  const sh = v.filter(kisaMi), uz = v.filter(x => !kisaMi(x));
  const link = x => `<a href="https://www.youtube.com/watch?v=${esc(x.id)}" target="_blank" rel="noopener">${esc((x.baslik || '').replace(/ ?#shorts/i, ''))}</a>`;
  const gun = x => Math.max(1, (Date.now() - new Date(x.tarih)) / 864e5);
  const izl = v.reduce((a, x) => a + x.izlenme, 0), beg = v.reduce((a, x) => a + x.begeni, 0);
  return `<div class="analiz-ozet">
      <div><b>${n(ort(uz, x => x.izlenme))}</b><span>uzun video ort. izlenme (${uz.length})</span></div>
      <div><b>${n(ort(sh, x => x.izlenme))}</b><span>Short ort. izlenme (${sh.length})</span></div>
      <div><b>${yuzde(beg, izl)}</b><span>beğeni oranı (beğeni/izlenme)</span></div>
      <div><b>${n(YS.abone)}</b><span>abone · ${yuzde(YS.abone || 0, izl)} dönüşüm</span></div></div>
    <div class="analiz-izgara">
      ${sirali('🔥 En çok izlenen', v, x => x.izlenme, x => n(x.izlenme), link)}
      ${sirali('👍 En çok beğenilen', v, x => x.begeni, x => n(x.begeni), link)}
      ${sirali('💚 En yüksek beğeni oranı', v.filter(x => x.izlenme >= 20), x => x.begeni / x.izlenme, x => yuzde(x.begeni, x.izlenme), link)}
      ${sirali('⚡ Günlük en hızlı', v, x => x.izlenme / gun(x), x => n(Math.round(x.izlenme / gun(x))) + '/gün', link)}
    </div>
    <p class="ipucu">Short = 3 dk ve altı. İzlenme saati ve abone YouTube Analytics'ten (2–3 gün gecikmeli).</p>`;
}
function igAnaliz(m, h) {
  const link = x => `<a href="${esc(x.link)}" target="_blank" rel="noopener">${esc(IG_TUR[x.tur] || '')}: ${esc(x.metin || '(metinsiz)')}</a>`;
  const etk = x => (x.begeni + x.yorum) / Math.max(1, x.izlenme || 0);
  const turler = Object.entries(m.reduce((a, x) => ((a[x.tur] ||= []).push(x), a), {}));
  const saatler = Object.entries(m.reduce((a, x) => { const s = new Date(x.zaman).toLocaleTimeString('tr-TR', { timeZone: TZ, hour: '2-digit' }) + ':00'; (a[s] ||= []).push(x); return a; }, {})).sort();
  return `<div class="analiz-ozet">
      <div><b>${n(h?.followers_count)}</b><span>takipçi</span></div>
      <div><b>${n(ort(m, x => x.izlenme || 0))}</b><span>gönderi başı ort. izlenme</span></div>
      <div><b>${yuzde(m.reduce((a, x) => a + x.begeni + x.yorum, 0), m.reduce((a, x) => a + (x.izlenme || 0), 0))}</b><span>etkileşim oranı</span></div>
      <div><b>${n(m.reduce((a, x) => a + x.yorum, 0))}</b><span>toplam yorum</span></div>
      <div><b>${n(m.reduce((a, x) => a + (x.kaydetme || 0), 0))}</b><span>toplam kaydetme</span></div>
      <div><b>${n(m.reduce((a, x) => a + (x.paylasim || 0), 0))}</b><span>toplam paylaşım</span></div></div>
    <div class="analiz-izgara">
      ${sirali('🔥 En çok izlenen', m, x => x.izlenme || 0, x => n(x.izlenme), link)}
      ${sirali('❤️ En çok beğenilen', m, x => x.begeni, x => n(x.begeni), link)}
      ${sirali('💬 En çok yorum', m, x => x.yorum, x => n(x.yorum), link)}
      ${sirali('🔖 En çok kaydedilen', m, x => x.kaydetme || 0, x => n(x.kaydetme), link)}
      ${sirali('📤 En çok paylaşılan', m, x => x.paylasim || 0, x => n(x.paylasim), link)}
      ${sirali('💚 En yüksek etkileşim', m.filter(x => x.izlenme), etk, x => yuzde(x.begeni + x.yorum, x.izlenme), link)}
      <div class="analiz-kutu"><h4>📦 Türe göre ortalama</h4><ol>${turler.map(([t, l]) => `<li>${IG_TUR[t] || t} (${l.length})<b>${n(ort(l, x => x.izlenme || 0))} izl · ${n(ort(l, x => x.begeni))} ♥</b></li>`).join('') || '<li>Veri yok</li>'}</ol></div>
      <div class="analiz-kutu"><h4>🕖 Paylaşım saatine göre</h4><ol>${saatler.map(([s, l]) => `<li>${s} (${l.length})<b>${n(ort(l, x => x.izlenme || 0))} izl</b></li>`).join('') || '<li>Veri yok</li>'}</ol></div>
    </div>
    <p class="ipucu">Hesaptaki tüm gönderilerden hesaplanır (saatte bir; eski gönderilerin sayıları sırayla yenilenir). Saat tablosu dolunca en iyi Reels saatlerini buna göre seçeceğim.</p>`;
}
const YSK = {};
async function ytIstat(k = 'ng', on = 'yt') {
  if (!YSK[k]) { try { YSK[k] = await fetch('/api/ytistat?k=' + k).then(r => r.json()); } catch (e) { return; } }
  if (!V) return; komuta(); const YS = YSK[k], el = id => document.getElementById(on + '-' + id); if (!el('istat')) return;
  const R = YS.resmi && !YS.resmi.hata ? YS.resmi : null;
  const hepsi = YS.videolar || [], v = hepsi.filter(x => !x.planli && (x.durum ?? 'public') === 'public'), izl = v.reduce((a, x) => a + x.izlenme, 0), beg = v.reduce((a, x) => a + x.begeni, 0);
  el('istat').innerHTML = `<div class="kutu"><b>${n(YS.abone)}</b><span>abone</span></div><div class="kutu"><b>${n(v.length ? izl : null)}</b><span>toplam izlenme (${v.length} video)</span></div>
    <div class="kutu"><b>${n(v.length ? beg : null)}</b><span>toplam beğeni</span></div><div class="kutu"><b>${v.length ? n(Math.max(...v.map(x => x.izlenme))) : '–'}</b><span>en çok izlenen</span></div>`
    + (R ? `<div class="kutu"><b>${n(R.yil.saat)} / ${n(SAAT_HEDEF())}</b><span>izlenme saati (son 12 ay, uzun video)</span><div class="cubuk"><i style="width:${Math.min(100, 100 * R.yil.saat / SAAT_HEDEF())}%"></i></div></div>
    <div class="kutu"><b>${n(R.abone)} / 1000</b><span>abone (para kazanma şartı)</span><div class="cubuk"><i style="width:${Math.min(100, R.abone / 10)}%"></i></div></div>
    <div class="kutu"><b>+${n(R.yil.aboneKazanc)} / −${n(R.yil.aboneKayip)}</b><span>abone kazanılan / kaybedilen (12 ay)</span></div>
    <div class="kutu"><b>${n(hepsi.filter(x => x.planli).length)}</b><span>planlı video (henüz yayında değil)</span></div>`
    : `<p class="ipucu">${YS.resmi?.hata ? 'Google bağlantı hatası: ' + esc(YS.resmi.hata) : 'Google girişi bekleniyor: bağlanınca gerçek abone ve izlenme saati görünür.'}</p>`);
  el('analiz').innerHTML = v.length ? ytAnaliz(v, YS) : '<p class="soluk">Henüz yayında video yok.</p>';
  const pl = hepsi.filter(x => x.planli).sort((a, b) => a.tarih.localeCompare(b.tarih));
  if (el('plan')) el('plan').innerHTML = pl.map(x => { const d = new Date(x.tarih);
    return `<div class="olay"><span class="saat">${kisaGun(d)} ${saat(d)}</span><span class="rozet r-yt">${kisaMi(x) ? 'Short' : 'Uzun'}</span>
      <span class="yazi"><a href="https://studio.youtube.com/video/${esc(x.id)}/edit" target="_blank" rel="noopener">${esc(x.baslik)}</a><br><small style="color:var(--soluk)">${haftaGunu(d)}</small></span><span class="durum d-mavi">Planlı</span></div>`; }).join('')
    || '<div class="bos">Kanalda planlı video yok.</div>';
  el('son').innerHTML = v.map(x => `<a class="medya" href="https://www.youtube.com/watch?v=${esc(x.id)}" target="_blank" rel="noopener"><img loading="lazy" src="https://i.ytimg.com/vi/${esc(x.id)}/mqdefault.jpg" alt="" style="aspect-ratio:16/9">
    <div><span>▶ ${n(x.izlenme)}</span><span>👍 ${n(x.begeni)}</span><span>${kisaGun(new Date(x.tarih))}</span></div><small class="m-baslik">${esc(x.baslik)}</small></a>`).join('') || '<div class="bos">Henüz yayında video yok.</div>';
}

// ---------- BULUT YÜKLEME (YouTube) ----------
const YT_DURUM = { bekliyor: ['Sırada', 'mavi'], yukleniyor: ['Yükleniyor…', 'altin'], kapak: ['Kapak konuyor…', 'altin'], son: ['Bitiriliyor…', 'altin'], tamam: ['Yüklendi ✓', 'yesil'], hata: ['Hata', 'kirmizi'] };
const KANAL_AD = { cf: 'Çizgi Film TR', cfe: 'Çizgi Film EN', ng: 'Nur Gecesi', en: 'Noor at Night', da: 'Dusk Atlas', dv: 'Anneyim, Soruyorum', ase: 'Asecko Studio', bk: 'Bakakaldın' };
function ytSira(k = 'ng', hedef = '#yt-sira') {
  const l = [...(V.ytsira || [])].filter(g => (g.kanal || 'ng') === k).sort((a, b) => (b.eklendi || 0) - (a.eklendi || 0)).slice(0, 25);
  if (!$(hedef)) return;
  $(hedef).innerHTML = l.length ? l.map(g => { const d = YT_DURUM[g.durum] || YT_DURUM.bekliyor, z = g.yayin ? new Date(g.yayin) : null;
    const yuzdeY = g.boyut ? Math.round(100 * (g.ofset || 0) / g.boyut) : 0;
    return `<div class="olay"><span class="saat">${z ? kisaGun(z) + ' ' + saat(z) : 'hemen'}</span><span class="rozet r-yt">${esc(KANAL_AD[g.kanal] || g.kanal)}</span>
      <span class="yazi">${g.video ? `<a href="https://www.youtube.com/watch?v=${esc(g.video)}" target="_blank" rel="noopener">${esc(g.baslik)}</a>` : esc(g.baslik)}
      ${g.eski_sil ? `<br><small style="color:var(--soluk)">Eski video ${g.silindi ? 'silindi ✓' : 'yenisi yüklenince silinecek'}</small>` : ''}
      ${g.hata ? `<br><small class="hata">${esc(g.hata)}</small>` : ''}</span>
      <span class="durum d-${d[1]}">${d[0]}${g.durum === 'yukleniyor' ? ' %' + yuzdeY : ''}</span></div>`; }).join('')
    : '<div class="bos">Kuyruk boş.</div>';
}

// ---------- PROJELER (sol menü kartları) ----------
const KANAL_SAYFA = { 'ng-en': 'en', dusk: 'da', 'dort-vida': 'dv', asecko: 'ase', bakakaldin: 'bk' };
const kanalBolum = k => `<div class="istat" id="k${k}-istat"></div>
  <details class="analiz" open><summary>📊 Detaylı analiz</summary><div id="k${k}-analiz"></div></details>
  <h3 class="ara">Planlanan videolar (kanalda)</h3><div id="k${k}-plan"></div>
  <h3 class="ara">Buluttan otomatik yükleme</h3><div id="k${k}-sira"></div>
  <h3 class="ara">Kanalda son videolar</h3><div id="k${k}-son" class="izgara"></div>`;
const sayi = n => n == null ? '–' : Number(n).toLocaleString('tr-TR');
function fbBolum() {
  const F = V.fb; if (!F) return '<div class="bos">Facebook istatistiği ilk kez saat başını 30 geçe toplanır.</div>';
  if (F.hata) return `<div class="bos hata">Facebook: ${esc(F.hata)}</div>`;
  const h = F.hesap || {}, i = F.ins28 || {}, g = F.gonderi || [];
  const k = [[h.takipci, 'Takipçi'], [h.begeni, 'Sayfa beğenisi'], [g.length, 'Gönderi (son 25)'], [i.page_media_view, 'Görüntülenme (28 gün)'], [i.page_total_media_view_unique, 'Tekil izleyici (28 gün)'],
    [i.page_post_engagements, 'Etkileşim (28 gün)'], [i.page_views_total, 'Sayfa ziyareti (28 gün)'], [i.page_daily_follows_unique, 'Yeni takip (28 gün)'], [i.page_video_views, 'Video izlenme (28 gün)']];
  return `<div class="istat">${k.map(([d, e]) => `<div class="kutu"><b>${sayi(d)}</b><span>${e}</span></div>`).join('')}</div>
    <small style="color:var(--soluk)">Son güncelleme ${saat(new Date(F.t))} · her saat yenilenir</small>
    <h3 class="ara">Önümüzdeki 14 gün</h3>${fbTakvim()}<h3 class="ara">Sayfadaki son gönderiler</h3>${g.map(x => `<div class="olay"><span class="saat">${esc((x.zaman || '').slice(0, 10))}</span><span class="yazi"><a href="${esc(x.link)}" target="_blank" rel="noopener"><b>${esc(x.metin || '(metinsiz)')}</b></a><br><small style="color:var(--soluk)">❤ ${sayi(x.tepki)} · 💬 ${sayi(x.yorum)} · ↗ ${sayi(x.paylasim)}</small></span></div>`).join('') || '<div class="bos">Henüz gönderi yok.</div>'}`;
}
function shopierBolum() {
  const S = V.shopier;
  if (!S) return '<div class="bos">Shopier verisi ilk kez birkaç dakika içinde gelir.</div>';
  if (S.hata) return `<div class="bos hata">${esc(S.hata)}</div>`;
  return `<div class="istat">${[[S.siparis, 'Sipariş'], [S.ciro, 'Ciro (TL)'], [S.bekleyen, 'Teslim bekleyen']].map(([d, e]) => `<div class="kutu"><b>${sayi(d)}</b><span>${e}</span></div>`).join('')}</div>
    <small style="color:var(--soluk)">Shopier son kontrol ${saat(new Date(S.t))} · 30 dakikada bir</small>
    <h3 class="ara">Son siparişler</h3>${(S.son || []).map(x => `<div class="olay"><span class="saat">${esc(String(x.zaman || '').slice(0, 10))}</span><span class="yazi"><b>${esc(x.urun || x.id)}</b><br><small style="color:var(--soluk)">${sayi(x.tutar)} TL · ${esc(x.durum)} · PDF: ${esc(x.teslim || 'bekliyor')}</small></span></div>`).join('') || '<div class="bos">Henüz sipariş yok.</div>'}`;
}
const OZEL_BOLUM = { facebook: fbBolum, gelir: shopierBolum };
// Her marka kendi kutusunda, alt sayfalar aynı sırada: YouTube, Instagram, Facebook, Planlar. Kanalı olmayan projeler "Genel" kutusunda.
const MARKA = [['dort-vida', 'TR', 1], ['asecko', 'TR', 1], ['ng-en', 'EN'], ['dusk', 'EN'], ['bakakaldin', 'TR']];
function igHesap(I, suz, ad) {  // Nur Gecesi dışındaki Instagram hesabı: sayılar, 14 gün, son gönderiler
  const h = I?.hesap, m = I?.medya || []; if (!h) return '<div class="bos">İstatistik bekleniyor (saatte bir güncellenir).</div>';
  let t = ''; for (let i = 0; i < 14; i++) { const gk = gunKey(new Date(Date.now() + i * 864e5)), l = V.sira.filter(g => suz(g) && gunKey(new Date(g.zaman)) === gk).sort((a, b) => new Date(a.zaman) - new Date(b.zaman)); if (l.length || i < 2) t += gunKutu(i, new Date(gk + 'T12:00:00+03:00'), l.map(g => gonderiSatir(g)).join('') || '<div class="slot bos-slot bosgun">Paylaşım yok</div>'); }
  const izlenmeVar = m.some(x => x.izlenme != null);
  return `<div class="istat"><div class="kutu"><b>${n(h.followers_count)}</b><span>takipçi</span></div><div class="kutu"><b>${n(h.media_count)}</b><span>gönderi</span></div>
      ${izlenmeVar ? `<div class="kutu"><b>${n(m.reduce((a, x) => a + (x.izlenme || 0), 0))}</b><span>toplam izlenme</span></div>` : ''}<div class="kutu"><b>${n(m.reduce((a, x) => a + x.begeni, 0))}</b><span>toplam beğeni</span></div><div class="kutu"><b>${n(m.reduce((a, x) => a + x.yorum, 0))}</b><span>toplam yorum</span></div></div>
    <details class="analiz"><summary>📊 Detaylı analiz</summary>${igAnaliz(m, h)}</details>
    ${izlenmeVar ? '' : '<p class="ipucu">İzlenme sayısı için ek izin gerekiyor; beğeni ve yorumlar güncel.</p>'}
    <h3 class="ara">Önümüzdeki 14 gün</h3><div class="ig-takvim">${t}</div>
    <h3 class="ara">Son gönderiler</h3><div class="izgara">${m.slice(0, 12).map(x => `<a class="medya" href="${esc(x.link)}" target="_blank" rel="noopener">${x.resim ? `<img loading="lazy" src="${esc(x.resim)}" alt="">` : '<img alt="">'}<div>${x.izlenme != null ? `<span>▶ ${n(x.izlenme)}</span>` : ''}<span>♥ ${n(x.begeni)}</span><span>💬 ${n(x.yorum)}</span></div></a>`).join('')}</div>`;
}
function projeler() {
  const P = V.projeler || [], bul = id => P.find(p => p.id === id), dg = (s, ic) => `<button data-s="${s}">${ic}</button>`;
  const Y = '<i class="nokta yt"></i>YouTube', I = '<i class="nokta ig"></i>Instagram';
  const markali = new Set([...MARKA.map(m => m[0]), 'facebook', 'cocuk-dizi']), genel = P.filter(p => !markali.has(p.id));
  const cz = bul('cocuk-dizi');  // Nur Gecesi'nin üstünde
  $('#cizgi-menu').innerHTML = cz ? `<div class="kg"><div class="kg-bas">🐌 ${CZ('tr')} <small>TR + EN</small></div>${dg('p-cocuk-dizi', Y + ' Türkçe')}${dg('p-cocuk-dizi-en', Y + ' İngilizce')}${dg('p-cocuk-dizi-plan', '📋 Planlar')}</div>` : '';
  $('#proje-menu').innerHTML = MARKA.filter(([id]) => bul(id)).map(([id, dil, ig]) => { const p = bul(id); return `<div class="kg"><div class="kg-bas"><span>${esc(p.ikon || '•')} ${esc(p.ad.split(' / ')[0])}</span> <small>${dil}</small></div>${dg('p-' + id, Y)}${ig ? dg(`p-${id}-ig`, I) : ''}${dg(`p-${id}-plan`, '📋 Planlar')}</div>`; }).join('')
    + (genel.length ? `<div class="kg"><div class="kg-bas"><span>🗂 Genel</span></div>${genel.map(p => dg('p-' + p.id, `${esc(p.ikon || '•')} ${esc(p.ad.replace(/ \(.*/, ''))}`)).join('')}</div>` : '');
  const say = (id, bas, ic) => `<section id="s-p-${id}" class="sayfa ${location.hash === '#p-' + id ? 'aktif' : ''}"><div class="sayfa-bas"><h1>${bas}</h1></div>${ic}</section>`;
  const adimlar = p => (p.adimlar || []).map(a => { const ad = PLAN_DURUM[a.durum] || PLAN_DURUM.fikir; return `<div class="olay"><span class="saat">${esc(a.zaman || '')}</span><span class="yazi"><b>${esc(a.baslik)}</b>${a.detay ? `<br><small style="color:var(--soluk)">${esc(a.detay)}</small>` : ''}</span><span class="durum d-${ad[1]}">${ad[0]}</span></div>`; }).join('') || '<div class="bos">Henüz adım yok.</div>';
  const link = p => (p.linkler || []).length ? `<div class="linkler">${p.linkler.map(l => `<a class="btn kucuk" href="${esc(l.url)}" target="_blank" rel="noopener">${esc(l.ad)} ↗</a>`).join('')}</div>` : '';
  const ozet = p => p.ozet ? `<div class="proje-ozet">${esc(p.ozet)}</div>` : '';
  const kut = p => (p.istat || []).length ? `<div class="istat">${p.istat.map(x => `<div class="kutu"><b>${esc(x.deger)}</b><span>${esc(x.etiket)}</span></div>`).join('')}</div>` : '';
  $('#proje-sayfalar').innerHTML = P.map(p => { const m = MARKA.find(x => x[0] === p.id), ad = esc(p.ad), d = PLAN_DURUM[p.durum] || PLAN_DURUM.fikir;
    if (p.id === 'cocuk-dizi') return say(p.id, `YouTube · ${CZ('tr')}`, link(p) + kanalBolum('cf')) + say(p.id + '-en', `YouTube · ${CZ('en')}`, link(p) + kanalBolum('cfe')) + say(p.id + '-plan', `Planlar · ${CZ('tr')}`, ozet(p) + kut(p) + adimlar(p));
    if (m) return say(p.id, `YouTube · ${ad}`, link(p) + kanalBolum(KANAL_SAYFA[p.id])) + (m[2] ? say(p.id + '-ig', (h => `Instagram <a class="hesap" href="https://www.instagram.com/${h}/" target="_blank" rel="noopener">@${h} ↗</a>`)(p.id === 'dort-vida' ? 'anneyim.soruyorum' : 'atigamestudio'), p.id === 'dort-vida' ? igHesap(V.istatAs, asMi) : igHesap(V.istatAti, atiMi)) : '') + say(p.id + '-plan', `Planlar · ${ad}`, ozet(p) + kut(p) + adimlar(p));
    return say(p.id, `${esc(p.ikon || '')} ${ad} <span class="durum d-${d[1]}">${d[0]}</span>`, ozet(p) + link(p) + kut(p) + (OZEL_BOLUM[p.id] ? OZEL_BOLUM[p.id]() : '') + '<h3 class="ara">Adımlar</h3>' + adimlar(p)); }).join('');
}
function uyarilar() {
  const U = V.uyarilar;
  // eski hata raporu: aynı ad rapordan SONRA hazir/shorts'a başarıyla yüklendiyse gösterme
  if (!V._basari && (U?.l || []).some(u => u.id.startsWith('hr:'))) {
    V._basari = {};
    Promise.all(['hazir', 'shorts'].map(et => fetch('https://api.github.com/repos/AtiGameStudio/dusk-atlas/releases/tags/' + et).then(r => r.ok ? r.json() : null).catch(() => null)))
      .then(rs => { for (const r of rs) for (const a of r?.assets || []) if (/\.mp4$/.test(a.name)) { const k = a.name.replace(/^short_/, '').replace(/\.mp4$/, ''); V._basari[k] = Math.max(V._basari[k] || 0, Date.parse(a.updated_at)); } uyarilar(); });
  }
  const eski = u => { const m = u.id.match(/^hr:(.+)_hata\.txt(.+)$/); return m && (V._basari?.[m[1]] || 0) > Date.parse(m[2]); };
  const l = (U?.l || []).filter(u => !V.tamamlar['uy:' + u.id] && !eski(u));
  if (!U || Date.now() - U.t > 75 * 60e3) l.unshift({ id: 'bekci', kaynak: 'Bulut', baslik: 'Hata bekçisi ' + (U ? Math.round((Date.now() - U.t) / 60e3) + ' dakikadır' : 'hiç') + ' çalışmadı', detay: 'Bulut zamanlayıcısı durmuş olabilir' });
  $('#uyarilar').innerHTML = l.length ? `<div class="uyari-kutu"><b>⚠ Bekçi ${l.length} sorun buldu</b> — komutu kopyala, Claude'a yapıştır.
      <button class="btn kucuk ana" data-uyari="1">📋 Düzeltme komutunu kopyala</button>
      ${l.map(u => `<div class="olay"><span class="rozet r-yt">${esc(u.kaynak)}</span><span class="yazi"><b>${esc(u.baslik)}</b><br><small style="color:var(--soluk)">${esc(u.detay)}</small></span><button class="btn kucuk" data-tamam="uy:${esc(u.id)}">Gizle</button></div>`).join('')}</div>`
    : `<div class="bos ok">✓ Bekçi sorun bulmadı${U ? ' (son kontrol ' + saat(new Date(U.t)) + ')' : ''}.</div>`;
  V._uyariMetin = 'Kanka bekçi panelde şu sorunları buldu, hepsini incele ve düzelt:\n' + l.map(u => `- [${u.kaynak}] ${u.baslik}: ${u.detay}`).join('\n');
}
function promptlar() {
  const l = (V.promptlar || []).filter(p => !V.tamamlar['pr:' + p.id]);
  $('#promptlar').innerHTML = l.length ? l.map(p => `<div class="prompt"><div class="ust-s"><b>${esc(p.baslik)}</b><span style="display:flex;gap:6px">
      <button class="btn kucuk ana" data-prompt="${esc(p.id)}">📋 Kopyala</button><button class="btn kucuk" data-tamam="pr:${esc(p.id)}">Verdim ✓</button></span></div>
      <pre>${esc(p.metin)}</pre></div>`).join('') : '<div class="bos ok">✓ Şu an vereceğin bir komut yok.</div>';
}
YT_DURUM.planli = YT_DURUM.tamam;

// ---------- PLANLAR ----------
const PLAN_DURUM = { fikir: ['Fikir', 'soluk'], sirada: ['Sırada', 'mavi'], hazirlaniyor: ['Hazırlanıyor', 'altin'], hazir: ['Hazır', 'yesil'], yayinda: ['Yayında ✓', 'yesil'], deneme: ['Deneme', 'altin'] };
function planlar() {
  const l = V.nur.planlar || [], gruplar = {};
  for (const p of l) (gruplar[p.grup || 'Diğer'] ||= []).push(p);
  $('#plan-liste').innerHTML = Object.entries(gruplar).map(([g, ps]) => `<h3 class="ara">${esc(g)}</h3>` + ps.map(p => { const d = PLAN_DURUM[p.durum] || PLAN_DURUM.fikir;
    return `<div class="olay"><span class="saat">${esc(p.zaman || '')}</span><span class="rozet r-${p.kanal === 'ig' ? 'ig' : 'yt'}">${p.kanal === 'ig' ? 'Instagram' : 'YouTube'}</span><span class="yazi"><b>${esc(p.baslik)}</b>${p.detay ? `<br><small style="color:var(--soluk)">${esc(p.detay)}</small>` : ''}</span><span class="durum d-${d[1]}">${d[0]}</span></div>`; }).join('')).join('')
    || '<div class="bos">Plan listesi boş.</div>';
}

// ---------- INSTAGRAM ----------
const atiMi = g => g.hesap === 'ati', asMi = g => g.hesap === 'as', digerMi = g => atiMi(g) || asMi(g);  // ati = @atigamestudio, as = @anneyim.soruyorum
const fbMi = g => g.kanal === 'fb' || /^FB:/.test(g.baslik || '');
const temizAd = g => String(g.baslik || '').replace(/^FB:\s*/, '');
const gonderiSatir = (g, tur) => { const d = IG_DURUM[g.durum] || IG_DURUM.bekliyor; return `<div class="slot" data-id="${esc(g.id)}"><span class="tur">${tur || IG_TUR[g.tur] || ''}</span><span class="s-saat">${saat(new Date(g.zaman))}</span><span class="s-yazi">${esc(temizAd(g))}</span>
          <span class="durum d-${d[1]}">${d[0]}</span>
          ${g.link ? `<a class="btn kucuk" href="${esc(g.link)}" target="_blank" rel="noopener">Aç ↗</a>` : ''}
          ${g.durum === 'bekliyor' ? '<button class="btn kucuk" data-ig="simdi">Şimdi paylaş</button>' : ''}
          ${g.durum === 'hata' ? '<button class="btn kucuk ana" data-ig="tekrar">Tekrar dene</button><button class="btn kucuk" data-ig="sil">Sil</button>' : ''}
          ${g.hata ? `<span class="hata">${esc(g.hata)}</span>` : ''}</div>`; };
// Facebook sayfasının 14 günü: sayfaya özel gönderiler + Instagram'dan otomatik kopyalananlar
function fbTakvim() {
  let h = ''; for (let i = 0; i < 14; i++) {
    const gk = gunKey(new Date(Date.now() + i * 864e5)), d = new Date(gk + 'T12:00:00+03:00');
    const l = V.sira.filter(g => gunKey(new Date(g.zaman)) === gk && g.tur !== 'hikaye' && !digerMi(g)).sort((a, b) => new Date(a.zaman) - new Date(b.zaman));
    h += gunKutu(i, d, l.map(g => fbMi(g) ? gonderiSatir(g, 'Sayfaya özel') : `<div class="slot"><span class="tur">IG'den</span><span class="s-saat">${saat(new Date(g.zaman))}</span><span class="s-yazi">${esc(temizAd(g))}</span><span class="durum d-soluk">otomatik kopya</span></div>`).join('') || '<div class="slot bos-slot bosgun">Paylaşım yok</div>');
  } return `<div class="ig-takvim">${h}</div>`;
}
const gunKutu = (i, d, ic) => `<div class="ig-gun ${i === 0 ? 'bugun' : ''}"><div class="gun-ad">${i === 0 ? 'Bugün' : i === 1 ? 'Yarın' : kisaGun(d)}<small>${haftaGunu(d)}</small></div><div class="slotlar">${ic}</div></div>`;
function instagram() {
  const h = V.istat?.hesap, m = V.istat?.medya || [];
  const izl = m.reduce((a, x) => a + (x.izlenme || 0), 0), beg = m.reduce((a, x) => a + (x.begeni || 0), 0);
  $('#ig-istat').innerHTML = `<div class="kutu"><b>${n(h?.followers_count)}</b><span>takipçi</span></div><div class="kutu"><b>${n(h?.media_count)}</b><span>gönderi</span></div>
    <div class="kutu"><b>${n(m.length ? izl : null)}</b><span>toplam izlenme</span></div><div class="kutu"><b>${n(m.length ? beg : null)}</b><span>toplam beğeni</span></div>`;
  $('#ig-analiz').innerHTML = m.length ? igAnaliz(m, h) : '<p class="soluk">İstatistik bekleniyor.</p>';
  const bu = gunKey(new Date()); let html = '';
  for (let i = 0; i < 14; i++) {
    const gk = gunKey(new Date(Date.now() + i * 864e5)), d = new Date(gk + 'T12:00:00+03:00');
    const gunun = V.sira.filter(g => !fbMi(g) && !digerMi(g) && gunKey(new Date(g.zaman)) === gk), kullanilan = new Set(), satir = [];
    for (const s of slotlar(gk)) {
      const g = gunun.find(x => x.tur === s.tur && !kullanilan.has(x));
      if (g) kullanilan.add(g); else if (new Date(gk + 'T' + s.saat + ':00+03:00') > new Date()) satir.push({ bos: true, ...s });
    }
    for (const g of gunun) satir.push({ g, saat: saat(new Date(g.zaman)), tur: g.tur });
    satir.sort((a, b) => a.saat.localeCompare(b.saat));
    if (!satir.length) satir.push({ yok: true });
    html += `<div class="ig-gun ${gk === bu ? 'bugun' : ''}"><div class="gun-ad">${i === 0 ? 'Bugün' : i === 1 ? 'Yarın' : kisaGun(d)}<small>${haftaGunu(d)}</small></div><div class="slotlar">${satir.map(x => x.yok ? '<div class="slot bos-slot" style="color:var(--soluk);border-color:var(--cizgi)">Bugün için başka paylaşım yok</div>' : x.bos
      ? `<div class="slot bos-slot"><span class="tur">${IG_TUR[x.tur]}</span><span class="s-saat">${x.saat}</span><span class="s-yazi">Boş — Claude hazırlayacak</span></div>`
      : gonderiSatir(x.g)).join('')}</div></div>`;
  }
  $('#ig-takvim').innerHTML = html;
  $('#ig-son').innerHTML = m.length ? m.slice(0, 12).map(x => `<a class="medya" href="${esc(x.link)}" target="_blank" rel="noopener">${x.resim ? `<img loading="lazy" src="${esc(x.resim)}" alt="">` : '<img alt="">'}
    <div><span>▶ ${n(x.izlenme)}</span><span>♥ ${n(x.begeni)}</span><span>💬 ${n(x.yorum)}</span></div></a>`).join('') : '<div class="bos">İstatistik bekleniyor (saatte bir güncellenir).</div>';
}

async function yukle() {
  const [p, y] = await Promise.all([fetch('/api/panel').then(r => r.json()), YT ? YT : fetch('/veri/yt.json?' + Date.now()).then(r => r.json())]);
  V = p; YT = y; PLT.cf = KANAL_AD.cf = CZ('tr'); PLT.cfe = KANAL_AD.cfe = CZ('en'); V.tamamlar ||= {}; V.yuklendi ||= {};
  const aktif = document.querySelector('.sayfa.aktif')?.id;
  const now = new Date();
  $('#tarih').textContent = gunAd(now);
  const a = senin(), b = benim();
  $('#selam-alt').textContent = a ? `Sende ${a} iş var. Benim listemde ${b} iş var.` : `Senden beklenen bir şey yok. Benim listemde ${b} iş var.`;
  youtube(); instagram(); planlar(); ytSira(); projeler(); promptlar(); uyarilar();
  for (const k of ['cf', 'cfe', 'en', 'da', 'dv', 'ase', 'bk']) { ytSira(k, `#k${k}-sira`); ytIstat(k, 'k' + k); }
  if (YSK.ng) ytIstat(); komuta();
  const hedef = aktif?.startsWith('s-p-') ? aktif.slice(2) : (ilkSekme.startsWith('p-') && !V._ilk ? ilkSekme : null); V._ilk = 1;
  if (hedef) sekme(hedef);
}

function sekme(s) {
  document.querySelectorAll('#sekmeler button').forEach(b => b.classList.toggle('aktif', b.dataset.s === s));
  document.querySelectorAll('.sayfa').forEach(x => x.classList.toggle('aktif', x.id === 's-' + s));
  history.replaceState(null, '', '#' + s); scrollTo(0, 0);
}

document.addEventListener('click', async e => {
  const b = e.target.closest('button'); if (!b) return;
  try {
    if (b.dataset.s) return sekme(b.dataset.s);
    if (b.dataset.git) return sekme(b.dataset.git);
    if (b.dataset.suz) { takvimSuz = b.dataset.suz; return komuta(); }
    if (b.dataset.f) { ytFiltre = b.dataset.f; document.querySelectorAll('#yt-secici button').forEach(x => x.classList.toggle('aktif', x === b)); return youtube(); }
    if (b.dataset.kopya) { const v = tumVideolar().find(x => x.id === b.dataset.id); await navigator.clipboard.writeText(v[b.dataset.kopya]); const t = b.textContent; b.textContent = 'Kopyalandı ✓'; setTimeout(() => b.textContent = t, 1300); return; }
    if (b.dataset.sil) {
      if (!KLASOR) return bildir('Önce yukarıdan klasörü bağla');
      const v = tumVideolar().find(x => x.id === b.dataset.sil);
      if (!confirm(`${v.no} · ${v.kisa}\nVideo, kapak ve metin bilgisayardan silinsin mi?`)) return;
      const k = await klasordenSil(v); localStorage.setItem('silindi:' + v.id, '1');
      bildir(k ? `${k} dosya silindi ✓` : 'Dosya bulunamadı (zaten silinmiş olabilir)'); return youtube();
    }
    if (b.id === 'klasor-bagla') {
      if (!window.showDirectoryPicker) return bildir('Bu tarayıcı desteklemiyor (Chrome/Edge kullan)');
      KLASOR = await showDirectoryPicker({ id: 'nurgecesi', mode: 'readwrite' }); await idb(1, KLASOR); klasorDurum(); return bildir('Klasör bağlandı ✓');
    }
    if (b.dataset.uyari) { await navigator.clipboard.writeText(V._uyariMetin); return bildir('Kopyalandı — Claude sohbetine yapıştır'); }
    if (b.dataset.prompt) { await navigator.clipboard.writeText(V.promptlar.find(p => p.id === b.dataset.prompt).metin); return bildir('Kopyalandı — Claude sohbetine yapıştır'); }
    if (b.id === 'hatirlat') { await navigator.clipboard.writeText(b.dataset.metin); return bildir('Kopyalandı — Claude sohbetine yapıştır'); }
    if (!(b.dataset.yt || b.dataset.ytGeri || b.dataset.tamam || b.dataset.ig)) return;  // menü (☰) gibi düğmeler kilitlenmesin
    b.disabled = true;
    if (b.dataset.yt || b.dataset.ytGeri) {
      await post('/api/yt', { id: b.dataset.yt || b.dataset.ytGeri, yuklendi: !!b.dataset.yt });
      bildir(b.dataset.yt ? 'Yüklendi ✓ "Yüklenenler"e taşındı' : 'Geri alındı');
    }
    else if (b.dataset.tamam) { await post('/api/tamam', { id: b.dataset.tamam, cevap: 'Yaptım' }); bildir('Teşekkürler ✓'); }
    else if (b.dataset.ig) {
      if (b.dataset.ig === 'sil' && !confirm('Bu gönderi silinsin mi?')) { b.disabled = false; return; }
      await post('/api/ig/' + b.dataset.ig, { id: b.closest('[data-id]').dataset.id });
      bildir({ simdi: 'Paylaşılıyor, 1–2 dk sürer', tekrar: 'Tekrar deneniyor', sil: 'Silindi' }[b.dataset.ig]);
    }
    await yukle();
  } catch (err) { b.disabled = false; bildir(err.message); }
});

const q = new URLSearchParams(location.search);
if (q.has('baglandi')) { bildir(q.get('baglandi') === '1' ? 'Instagram bağlandı ✓' : 'Bağlandı ama yayın izni doğrulanamadı'); history.replaceState(null, '', '/'); }
const ilkSekme = location.hash.slice(1);
if (['youtube', 'instagram', 'planlar', 'takvim'].includes(ilkSekme)) sekme(ilkSekme);
idb().then(h => { KLASOR = h || null; klasorDurum(); }).catch(() => {});
yukle(); ytIstat();
setInterval(() => document.visibilityState === 'visible' && yukle(), 60000);

// mobil menü (çekmece)
(() => { const b = document.body, kapat = () => b.classList.remove('menu-acik');
  document.getElementById('menu-ac')?.addEventListener('click', () => b.classList.toggle('menu-acik'));
  document.getElementById('perde')?.addEventListener('click', kapat);
  document.getElementById('sekmeler')?.addEventListener('click', e => { if (e.target.closest('button')) { kapat(); scrollTo(0, 0); } });
})();

