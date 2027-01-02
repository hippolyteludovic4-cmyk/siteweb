# Génère les 5 modèles d'accueil à partir de la maquette d'accueil construite (../accueil/index.html).
# Chaque vN.html contient : <style>…</style>, le haut de page, puis <!--SIG--> et une section signature.
import re, json, pathlib
here = pathlib.Path(__file__).parent
base = (here.parent/'accueil'/'index.html').read_text()
base = base.replace('src="assets/', 'src="../accueil/assets/').replace('url(assets/', 'url(../accueil/assets/')
sym = re.search(r'<span class="t-sym">(<svg.*?</svg>)', base, re.S).group(1)
W, H = (here/'map-path.txt').read_text().split('\n')[0].split()
mpath = (here/'map-path.txt').read_text().split('\n')[1]
places = json.loads((here/'map-places.json').read_text())
nav = ['Plein cadre', 'Tableau des départs', 'Photo et billet', 'Par envie', 'Le carnet de voyage']
for i in range(1, 6):
    src = (here/f'v{i}.html').read_text()
    css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
    body = src.split('</style>', 1)[1]
    hero, sig = (body.split('<!--SIG-->') + [''])[:2]
    hero = hero.replace('{{SYMBOL}}', sym).replace('{{MAP}}', mpath).replace('{{MW}}', W).replace('{{MH}}', H)
    for k, (x, y) in places.items():
        hero = hero.replace('{{X:%s}}' % k, f'{x:.0f}').replace('{{Y:%s}}' % k, f'{y:.0f}')
    sig = sig.replace('{{SYMBOL}}', sym)
    fix = lambda t: re.sub(r' ([?!:;»])(?=[\s<])', '\u202f\\1', t).replace('« ', '«\u202f')
    hero, sig = fix(hero), fix(sig)
    html = base.replace('</style>', css + '\n</style>', 1)
    a = html.find('<section class="hero"'); a = a if a >= 0 else html.index('<section class="v3-hero"'); b = html.index('<section class="promesses"')
    html = html[:a] + hero + html[b:]
    if sig.strip():
        j = html.index('</section>', html.index('<section id="departs"')) + len('</section>')
        html = html[:j] + '\n\n' + sig + html[j:]
    bar = '<nav class="mod-bar" aria-label="Modèles">' + ''.join(
        f'<a href="modele-{n}.html"{" aria-current=\"page\"" if n == i else ""}>{n}. {t}</a>' for n, t in enumerate(nav, 1)) + '</nav>'
    html = html.replace('<body>', '<body>\n' + bar, 1)
    html = html.replace('</style>', '.mod-bar{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;background:#fff;padding:8px;font-family:Outfit,sans-serif;font-size:13px;border-bottom:1px solid #E6EAF1}.mod-bar a{padding:5px 12px;border-radius:999px;text-decoration:none;color:#101A2C;border:1px solid #D6DDE8}.mod-bar a[aria-current]{background:#13233F;color:#fff;border-color:#13233F}\n</style>', 1)
    (here/f'modele-{i}.html').write_text(html)
print('ok')
