// Dua kartı üretici: node nurgecesi/kart/kaydet.js <kartlar/x.json> <cikti_klasor>
// Çıktı: <ad>_<i>.jpg (1080x1350, müziksiz görsel kaydırmalı) + <ad>_<i>.mp4 (aynı görsel + müzik, sayfa başı SURE sn) + <ad>.txt (açıklama)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const puppeteer = require('puppeteer-core');
const [, , kartYol, CIK] = process.argv;
const kart = JSON.parse(fs.readFileSync(kartYol, 'utf8'));
const SURE = kart.sayfa_sure || 8, FF = process.env.FFMPEG || 'ffmpeg';
const chrome = process.env.CHROME || ['/usr/bin/google-chrome', 'C:/Program Files/Google/Chrome/Application/chrome.exe'].find(f => fs.existsSync(f));
fs.mkdirSync(CIK, { recursive: true });

(async () => {
  const br = await puppeteer.launch({ executablePath: chrome, headless: 'new', args: ['--no-sandbox', '--allow-file-access-from-files'] });
  const p = await br.newPage();
  await p.setViewport({ width: 540, height: 675, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(__dirname, 'kart.html'), { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.fonts.ready);
  for (let i = 0; i < kart.sayfalar.length; i++) {
    // font yüklenmeden ölçülürse sigdir yanlış boy seçer: çiz → fontları bekle → yeniden çiz
    await p.evaluate(async (k, i) => { window.ciz(k, i); await document.fonts.ready; window.ciz(k, i); }, kart, i);
    await new Promise(r => setTimeout(r, 300));
    await (await p.$('#k')).screenshot({ path: path.join(CIK, `${kart.ad}_${i + 1}.png`) });
    execFileSync(FF, ['-v', 'error', '-y', '-i', path.join(CIK, `${kart.ad}_${i + 1}.png`), '-q:v', '2', path.join(CIK, `${kart.ad}_${i + 1}.jpg`)]);
    fs.unlinkSync(path.join(CIK, `${kart.ad}_${i + 1}.png`));
    console.log('sayfa', i + 1);
  }
  await br.close();
  // müzik: tek parça, sayfalara bölünür (kaydırdıkça devam ediyormuş gibi)
  const n = kart.sayfalar.length, wav = path.join(CIK, kart.ad + '_muzik.wav');
  const m = kart.muzik || {};
  execFileSync(process.env.PYTHON || (process.platform === 'win32' ? 'python' : 'python3'), [path.resolve(__dirname, '../muzik.py'), wav, '--sure', String(n * SURE + 2), '--makam', m.makam || 'hicaz', '--tohum', String(m.tohum || 1)], { stdio: 'inherit' });
  for (let i = 0; i < n; i++) {
    execFileSync(FF, ['-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-i', path.join(CIK, `${kart.ad}_${i + 1}.jpg`),
      '-ss', String(i * SURE), '-t', String(SURE), '-i', wav,
      '-af', `afade=t=in:d=0.25,afade=t=out:st=${SURE - 0.4}:d=0.4,volume=${m.seviye || 0.9}`,
      '-t', String(SURE), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30',
      '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', path.join(CIK, `${kart.ad}_${i + 1}.mp4`)]);
  }
  fs.unlinkSync(wav);
  fs.writeFileSync(path.join(CIK, kart.ad + '.txt'), kart.aciklama || '');
  console.log('tamam', kart.ad);
})().catch(e => { console.error(e); process.exit(1); });
