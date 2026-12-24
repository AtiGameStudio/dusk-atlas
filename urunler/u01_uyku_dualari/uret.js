// PDF (gece + mürekkep dostu açık sürüm) + önizleme PNG
// NODE_PATH=<puppeteer-core'un node_modules klasörü> node urunler/u01_uyku_dualari/uret.js <cikti_klasor>
const path = require('path'), puppeteer = require('puppeteer-core');
const CIK = process.argv[2];
(async () => {
  const br = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new' });
  const p = await br.newPage();
  await p.goto('file://' + path.resolve(__dirname, 'kartlar.html'), { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.fonts.ready);
  for (const [sinif, ek] of [['', 'Gece'], ['acik', 'Murekkep_Dostu']]) {
    await p.evaluate(s => { document.body.className = s; }, sinif);
    await p.pdf({ path: path.join(CIK, `Nur_Gecesi_Yatmadan_Once_7_Sunnet_Dua_${ek}.pdf`), format: 'A4', printBackground: true, preferCSSPageSize: true });
    await p.setViewport({ width: 794, height: 1123, deviceScaleFactor: 1.5 });
    const s = await p.$$('.sayfa');
    for (let i = 0; i < s.length; i++) await s[i].screenshot({ path: path.join(CIK, `${ek}_sayfa_${i + 1}.png`) });
    const k = await p.$$('.kart');
    for (let i = 0; i < k.length; i++) await k[i].screenshot({ path: path.join(CIK, `${ek}_kart_${i + 1}.png`) });
  }
  await br.close(); console.log('tamam');
})();
