// Bekçi: saatte bir sorunları toplar → KV KAYIT 'uyarilar' [{id, kaynak, baslik, detay, t}]. Panel ana sayfada gösterir
// ve Claude'a yapıştırılacak komutu hazırlar. Kaynaklar: GitHub Actions başarısız işler (son 3 gün), "hata" release'i,
// kalite raporu KALDI, IG kuyruğu hataları, YouTube yükleme kuyruğu hataları/takılmaları.
const REPO = 'AtiGameStudio/dusk-atlas';
const gh = p => fetch('https://api.github.com/repos/' + REPO + p, { headers: { 'User-Agent': 'nur-gecesi-bekci', Accept: 'application/vnd.github+json' } }).then(r => r.ok ? r.json() : null);

export async function bekci(env) {
  const l = [], simdi = Date.now(), gun3 = simdi - 3 * 864e5;
  const runs = await gh('/actions/runs?per_page=25&exclude_pull_requests=true');
  if (runs?.workflow_runs) {
    const son = {};  // aynı iş adı + commit mesajı ilk satırı için en yeni sonuç geçerli (sonradan düzelen hata uyarı değil)
    for (const r of runs.workflow_runs) {
      const ad = (r.head_commit?.message || '').split('\n')[0];
      const k = r.name + '|' + ad.replace(/ \(.*$/, '');
      if (!(k in son)) son[k] = r;
    }
    for (const r of Object.values(son)) {
      // Maket deneme işleri: aynı iş sonradan başarıyla bittiyse eski hata uyarı değil
      if (r.name.startsWith('Maket') && runs.workflow_runs.some(x => x.name === r.name && x.conclusion === 'success' && x.created_at > r.created_at)) continue;
      if (r.conclusion === 'failure' && Date.parse(r.created_at) > gun3)
        l.push({ id: 'gh:' + r.id, kaynak: 'GitHub', baslik: `Bulut işi hata verdi: ${r.name}`, detay: (r.head_commit?.message || '').split('\n')[0] + ' · ' + r.html_url, t: Date.parse(r.created_at) });
    }
  }
  // önce hazir/shorts: hata raporundan SONRA aynı ad başarıyla yüklendiyse rapor eskidir (uyarı değil)
  const basari = {};
  for (const et of ['hazir', 'shorts']) {
    const rel = await gh('/releases/tags/' + et);
    for (const a of rel?.assets || []) {
      if (/\.mp4$/.test(a.name)) { const k = a.name.replace(/^short_/, '').replace(/\.mp4$/, ''); basari[k] = Math.max(basari[k] || 0, Date.parse(a.updated_at)); }
      if (/\.kaldi$|_kaldi\.txt$/.test(a.name) && Date.parse(a.updated_at) > gun3)
        l.push({ id: 'kk:' + a.name, kaynak: 'Kalite', baslik: `Kalite kontrolünden KALDI: ${a.name}`, detay: a.browser_download_url, t: Date.parse(a.updated_at) });
    }
  }
  const hata = await gh('/releases/tags/hata');
  for (const a of hata?.assets || []) {
    const t = Date.parse(a.updated_at), k = a.name.replace(/_hata\.txt$/, '');
    if (t > gun3 && !((basari[k] || 0) > t))
      l.push({ id: 'hr:' + a.name + a.updated_at, kaynak: 'GitHub', baslik: `Hata raporu: ${a.name}`, detay: a.browser_download_url, t });
  }
  const ig = JSON.parse((await env.KAYIT.get('ng:sira')) || '[]');
  for (const g of ig) if (g.durum === 'hata') l.push({ id: 'ig:' + g.id, kaynak: 'Instagram', baslik: `Instagram gönderisi hata: ${g.baslik}`, detay: g.hata || '', t: Date.parse(g.zaman) || simdi });
  else if (g.durum === 'bekliyor' && Date.parse(g.zaman) < simdi - 40 * 60e3) l.push({ id: 'igg:' + g.id, kaynak: 'Instagram', baslik: `Instagram gönderisi zamanında çıkmadı: ${g.baslik}`, detay: 'Zamanı ' + g.zaman, t: simdi });
  const yt = JSON.parse((await env.KAYIT.get('yt:sira')) || '[]');
  for (const g of yt) {
    if (g.durum === 'hata' || (g.deneme >= 2 && g.hata)) l.push({ id: 'yt:' + g.id, kaynak: 'YouTube', baslik: `YouTube yüklemesi sorunlu: ${g.baslik}`, detay: g.hata || '', t: g.eklendi || simdi });
    else if (g.yayin && g.durum !== 'tamam' && Date.parse(g.yayin) - simdi < 3 * 3600e3) l.push({ id: 'ytg:' + g.id, kaynak: 'YouTube', baslik: `Yayına 3 saatten az kaldı ama yüklenmedi: ${g.baslik}`, detay: g.durum, t: simdi });
  }
  await env.KAYIT.put('uyarilar', JSON.stringify({ t: simdi, l }));
  return l.length;
}
