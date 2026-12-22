# Short metni: cfg["short"] → title, description, tags (+ isteğe bağlı title_tr, description_tr). Başlık >100 karakterse hata.
import json, sys
c = json.load(open(sys.argv[1], encoding='utf-8'))['short']
for k in ('title', 'title_tr'):
    if len(c.get(k, '')) > 100: sys.exit(f'{k} 100 karakteri asiyor: {len(c[k])}')
o = (['BAŞLIK:', c['title'], '', 'AÇIKLAMA:', c['description'], ''] if c.get('dil') == 'tr' else ['TITLE (EN):', c['title'], '', 'DESCRIPTION (EN):', c['description'], ''])
if c.get('tags'): o += ['ETİKETLER:' if c.get('dil') == 'tr' else 'TAGS:', ', '.join(c['tags']), '']
if c.get('title_tr'): o += ['--- Turkce ceviri (Studio > Altyazilar > Turkce) ---', 'BASLIK (TR):', c['title_tr'], '', 'ACIKLAMA (TR):', c.get('description_tr', ''), '']
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(o))
