// Genel ürün üretici: urunler/<uNN>/urun.html → PDF sürümleri + sayfa/kart PNG'leri
// node urunler/uret.js <urun klasörü> <cikti klasörü>
// urun.html içinde: <meta name="pdf" content="Dosya_On_Eki"> <meta name="surumler" content="Renkli=|Murekkep_Dostu=acik">
// <meta name="boyut" content="A4"> (A3 de olur). Sayfalar .sayfa, kartlar .kart.
const path = require('path'), fs = require('fs');
const puppeteer = require(process.env.PPT || 'C:/Users/ASUS/Desktop/KİŞİSEL/Development/DİĞER/Videoduzen/node_modules/puppeteer-core');
const [DIR, CIK] = [path.resolve(process.argv[2]), path.resolve(process.argv[3])];
fs.mkdirSync(CIK, { recursive: true });
(async () => {
  const br = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new' });
  const p = await br.newPage();
  await p.goto('file://' + path.join(DIR, 'urun.html'), { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.fonts.ready);
  const meta = await p.evaluate(() => Object.fromEntries([...document.querySelectorAll('meta[name]')].map(m => [m.name, m.content])));
  const boyut = meta.boyut || 'A4', px = boyut === 'A3' ? [1123, 1587] : [794, 1123];
  for (const s of (meta.surumler || 'Renkli=').split('|')) {
    const [ek, sinif] = s.split('=');
    await p.evaluate(c => { document.body.className = c || ''; }, sinif);
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(CIK, `${meta.pdf}_${ek}.pdf`), format: boyut, printBackground: true, preferCSSPageSize: true });
    await p.setViewport({ width: px[0], height: px[1], deviceScaleFactor: 1.5 });
    const ss = await p.$$('.sayfa');
    for (let i = 0; i < ss.length; i++) await ss[i].screenshot({ path: path.join(CIK, `${ek}_sayfa_${i + 1}.png`) });
    const kk = await p.$$('.kart');
    for (let i = 0; i < Math.min(kk.length, 12); i++) await kk[i].screenshot({ path: path.join(CIK, `${ek}_kart_${i + 1}.png`) });
  }
  await br.close(); console.log('tamam', meta.pdf);
})();
