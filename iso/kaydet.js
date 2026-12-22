// Kayıt / önizleme. iso/ klasörünü yerel sunucuda açar, window.render(t) ile kare kare çizer.
//  Kareler:  node iso/kaydet.js sokak --kare 3,20,40 --cikti <klasör>      (640x360 PNG)
//  Video:    node iso/kaydet.js sokak --cikti output/sokak.mp4 [--ses output/sokak.wav] [--bas 0 --son 60] [--v videolar/002.json]
// Chrome: CHROME ortam değişkeni ya da bilinen yollar. Bulutta (GPU yok) SwiftShader ile çalışır.
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const arg = (k, v) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : v; };
let puppeteer; try { puppeteer = require('puppeteer-core'); } catch { puppeteer = require(path.resolve(__dirname, '../../GoJump/araclar/test/node_modules/puppeteer-core')); }
const chrome = process.env.CHROME || ['/usr/bin/google-chrome', 'C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'].find(f => fs.existsSync(f));
const ad = process.argv[2] || 'sokak', kok = __dirname, cikti = arg('cikti', 'output');
const tip = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' };
const sv = http.createServer((q, r) => { const f = path.join(kok, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'content-type': tip[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(0, async () => {
  const linux = process.platform === 'linux';
  const br = await puppeteer.launch({ executablePath: chrome, headless: 'new', args: linux ? ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] : ['--ignore-gpu-blocklist'] });
  const pg = await br.newPage();
  pg.on('pageerror', e => console.log('SAYFA HATASI:', e.message)); pg.on('console', m => m.type() === 'error' && console.log('KONSOL:', m.text()));
  await pg.setViewport({ width: 700, height: 400 });
  await pg.goto(`http://localhost:${sv.address().port}/index.html?kayit=1&s=${ad}${arg('v') ? '&v=' + arg('v') : ''}${process.argv.includes('--kapak') ? '&kapak=1' : ''}`, { waitUntil: 'domcontentloaded' });
  await pg.waitForFunction('window.HAZIR', { timeout: 120000 });
  const kare = t => pg.evaluate(tt => { window.render(tt); return document.getElementById('c').toDataURL('image/png').split(',')[1]; }, t);
  if (arg('kare')) {
    fs.mkdirSync(cikti, { recursive: true });
    for (const t of arg('kare').split(',').map(Number)) { const t0 = Date.now(); const b = await kare(t); fs.writeFileSync(path.join(cikti, `${ad}_${String(t).padStart(5, '0')}.png`), Buffer.from(b, 'base64')); console.log(`kare t=${t} (${Date.now() - t0} ms)`); }
  } else {
    const cfgYol = arg('v') && path.join(kok, arg('v')), cfg = cfgYol ? JSON.parse(fs.readFileSync(cfgYol, 'utf8')) : {};
    const FPS = +arg('fps', cfg.fps || 30), SURE = await pg.evaluate(() => window.SURE), bas = +arg('bas', 0), son = +arg('son', SURE), ses = arg('ses');
    fs.mkdirSync(path.dirname(cikti), { recursive: true });
    const girdi = ['-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-'];
    // meal altyazısı: 1080p'de, düzgün yazı tipiyle (ASS), sahnenin piksel çözünürlüğünden bağımsız
    // buyut: "yumusak" = sahne yüksek çözünürlükte çizilir (illüstrasyon), lanczos; yoksa piksel sahne 3x neighbor
    const dik = !!cfg.dikey, RX = dik ? 1080 : 1920, RY = dik ? 1920 : 1080;
    let vf = cfg.buyut === 'yumusak' ? `scale=${RX}:${RY}:flags=lanczos` : 'scale=iw*3:ih*3:flags=neighbor', ffCwd;
    const ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [], st = cfg.altyaziStil || {};
    if (ALT.length && cfg.altyazi !== false && !process.argv.includes('--altyazisiz')) {
      const zt = s => { s = Math.max(0, s); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = (s % 60).toFixed(2).padStart(5, '0'); return `${h}:${String(m).padStart(2, '0')}:${x}`; };
      const temiz = t => String(t).replace(/[{}]/g, '').replace(/\n/g, ' ');
      let ass = `[Script Info]\nScriptType: v4.00+\nPlayResX: ${RX}\nPlayResY: ${RY}\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\n` +
        'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' +
        `Style: Meal,${st.font || 'Noto Serif'},${st.boy || (dik ? 54 : 44)},${st.renk || '&H00E6F0F5'},&H000000FF,${st.kenar || '&H00140C08'},&H96000000,${st.kalin ? -1 : 0},${st.italik ? -1 : 0},0,0,100,100,0.5,0,1,${st.cizgi || (dik ? 3 : 2.4)},${dik ? 2 : 1.6},${st.konum === 'ust' ? 8 : 2},${st.yan || (dik ? 90 : 300)},${st.yan || (dik ? 90 : 300)},${st.marj || (dik ? 560 : 64)},1\n\n` +
        '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n';
      ALT.forEach(([t0, t1, etiket, yazi], i) => {
        const son_ = ALT[i + 1] ? Math.min(ALT[i + 1][0] - .15, t1 + 1.5) : t1 + 1.5;
        if (son_ < bas || t0 > son) return;
        ass += `Dialogue: 0,${zt(t0 - .2 - bas)},${zt(son_ - bas)},Meal,,0,0,0,,{\\fad(450,450)}${st.etiket === false ? '' : `{\\fs${dik ? 34 : 27}\\c&H6AB4D8&\\b1}${temiz(etiket).toLocaleUpperCase('tr')}{\\r}\\N`}${temiz(yazi)}\n`;
      });
      const af = path.resolve(path.dirname(cikti), `alt_${path.basename(cikti, '.mp4')}.ass`);
      fs.writeFileSync(af, ass, 'utf8'); ffCwd = path.dirname(af);
      vf += `,subtitles=${path.basename(af)}`;
    }
    if (ses) girdi.push('-ss', String(bas), '-t', String(son - bas), '-i', ses);
    const ff = spawn(process.env.FFMPEG || 'ffmpeg', [...girdi, '-map', '0:v', ...(ses ? ['-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000'] : []),
      '-vf', vf, '-c:v', 'libx264', '-preset', 'medium', '-tune', 'animation', '-crf', arg('crf', '18'), ...(arg('maxrate') ? ['-maxrate', arg('maxrate'), '-bufsize', String(parseFloat(arg('maxrate')) * 2) + 'M'] : []), '-pix_fmt', 'yuv420p', '-r', String(FPS),
      '-movflags', '+faststart', '-shortest', path.resolve(cikti)], { stdio: ['pipe', 'ignore', 'pipe'], cwd: ffCwd });
    let hata = ''; ff.stderr.on('data', d => hata = (hata + d).slice(-2000));
    const n = Math.round((son - bas) * FPS), t0 = Date.now();
    for (let i = 0; i < n; i++) {
      const b = await kare(bas + i / FPS);
      if (!ff.stdin.write(Buffer.from(b, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 150 === 0) console.log(`kare ${i}/${n} (${((Date.now() - t0) / 1000).toFixed(0)} sn)`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    console.log(fs.existsSync(cikti) ? `BİTTİ: ${cikti} (${(fs.statSync(cikti).size / 1e6).toFixed(1)} MB, ${((Date.now() - t0) / 60000).toFixed(1)} dk)` : 'ffmpeg hata: ' + hata);
  }
  await br.close(); sv.close();
});
