// node uyudumu/kanal/ciz.js  -> profil.png (800) ve kapak.jpg (2560x1440; yazı güvenli alanda 1546x423)
const fs=require('fs'),path=require('path'),K=__dirname,y=[path.join(K,'../../../GoJump'),path.join(K,'../../../../OYUN/GoJump')].map(p=>p+'/araclar/test/node_modules/').find(fs.existsSync)
const pp=require(fs.existsSync(y+'puppeteer-core')?y+'puppeteer-core':y+'puppeteer');(async()=>{
const b=await pp.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless:'new'}),s=await b.newPage(),L=fs.readFileSync(K+'/logo.svg','utf8')
await s.setViewport({width:800,height:800});await s.setContent('<body style="margin:0">'+L);await s.screenshot({path:K+'/profil.png'})
await s.setViewport({width:2560,height:1440});await s.setContent(`<body style="margin:0;background:#f26b4e;width:2560px;height:1440px;position:relative;overflow:hidden;font-family:Bahnschrift">
<div style="position:absolute;left:540px;top:500px;width:440px;height:440px">${L}</div>
<div style="position:absolute;left:1010px;top:556px;color:#fff3dc;font:700 128px/1.02 Bahnschrift;letter-spacing:-2px">Anneyim,<br>Soruyorum</div>
<div style="position:absolute;left:1014px;top:838px;color:#4a1f2e;font:600 42px Bahnschrift">Hamilelikten okul öncesine, kaynağıyla</div>`)
await s.screenshot({path:K+'/kapak.jpg',type:'jpeg',quality:93});await b.close()})()
