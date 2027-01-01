# Assemble index.html : reprend le CSS de la maquette d'accueil, logo en ligne, motif des arches.
import re, pathlib, urllib.parse
here = pathlib.Path(__file__).parent
acc = here.parent/'accueil'
allp, sym = (acc/'paths.txt').read_text().split('\n')[:2]
base = re.search(r'<style>(.*?)</style>', (acc/'src.html').read_text(), re.S).group(1).replace('url(assets/', 'url(../accueil/assets/')
tile = ('<svg xmlns="http://www.w3.org/2000/svg" width="150" height="96" viewBox="0 0 150 96"><g fill="#ffffff" fill-opacity=".055">'
        f'<g transform="translate(10 8) scale(1.35)"><path d="{sym}" transform="translate(0 -4.242)"/></g>'
        f'<g transform="translate(85 56) scale(1.35)"><path d="{sym}" transform="translate(0 -4.242)"/></g></g></svg>')
html = (here/'src.html').read_text().replace('{{BASE_CSS}}', base)
html = (html.replace('{{ARCHES}}', 'data:image/svg+xml,' + urllib.parse.quote(tile))
            .replace('{{SYMBOL}}', f'<svg viewBox="0 4.242 37 20" aria-hidden="true"><path d="{sym}"/></svg>')
            .replace('{{LOGO}}', f'<svg viewBox="0 4.242 155 25.009" role="img" aria-hidden="true">{allp}</svg>'))
head, body = html.split('</style>', 1)
body = re.sub(r' ([?!:;»])(?=[\s<])', '\u202f\\1', body).replace('« ', '«\u202f')
(here/'index.html').write_text(head + '</style>' + body)
