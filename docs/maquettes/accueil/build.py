# Assemble index.html : logo en ligne + motif des arches en data URI.
import urllib.parse, pathlib
here = pathlib.Path(__file__).parent
allp, sym = (here/'paths.txt').read_text().split('\n')[:2]
logo = f'<svg viewBox="0 4.242 155 25.009" role="img" aria-hidden="true">{allp}</svg>'
tile = ('<svg xmlns="http://www.w3.org/2000/svg" width="150" height="96" viewBox="0 0 150 96">'
        f'<g fill="#ffffff" fill-opacity=".055"><g transform="translate(10 8) scale(1.35)"><path d="{sym}" transform="translate(0 -4.242)"/></g>'
        f'<g transform="translate(85 56) scale(1.35)"><path d="{sym}" transform="translate(0 -4.242)"/></g></g></svg>')
arches = 'data:image/svg+xml,' + urllib.parse.quote(tile)
symbol = f'<svg viewBox="0 4.242 37 20" aria-hidden="true"><path d="{sym}"/></svg>'
html = (here/'src.html').read_text().replace('{{SYMBOL}}', symbol).replace('{{LOGO}}', logo).replace('{{ARCHES}}', arches)
(here/'index.html').write_text(html)
