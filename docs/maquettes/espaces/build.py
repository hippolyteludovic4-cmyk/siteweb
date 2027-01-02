# Assemble les pages des espaces client et pro : CSS de base, en-tête et pied de page repris de l'accueil.
import re, pathlib
here = pathlib.Path(__file__).parent
acc = (here.parent/'accueil'/'index.html').read_text()
acc = acc.replace('src="assets/', 'src="../accueil/assets/').replace('url(assets/', 'url(../accueil/assets/')
base = re.search(r'<style>(.*?)</style>', acc, re.S).group(1)
header = re.search(r'<header class="top">.*?</header>', acc, re.S).group(0)
header = header.replace('href="#departs">Départs', 'href="../accueil/index.html#departs">Départs').replace('<a class="btn btn-o" href="#departs">Réserver</a>', '<a class="acct" href="client.html" aria-current="page"><span class="ico" aria-hidden="true">person</span><span class="acct-l">Marie</span></a>')
footer = re.search(r'<footer class="foot">.*?</footer>', acc, re.S).group(0)
logo = re.search(r'<a class="logo".*?</a>', header, re.S).group(0)
sym = re.search(r'<span class="t-sym">(<svg.*?</svg>)', acc, re.S).group(1)
css = (here/'espaces.css').read_text()
ITEMS = [('tableau','dashboard','Tableau de bord','pro-tableau.html',''),('calendrier','calendar_month','Calendrier','pro-calendrier.html',''),
 ('resa','confirmation_number','Réservations','#',''),('props','edit_calendar','Propositions de date','#','3'),('acts','local_activity','Mes activités','#',''),
 ('coupons','sell','Coupons de réduction','pro-coupons.html',''),('cadeaux','redeem','Bons cadeaux','pro-cadeaux.html',''),('avis','star','Avis','#',''),('paie','payments','Paiements','#',''),('reglages','settings','Réglages','#','')]
def side(cur):
    a=''.join(f'<a href="{h}"{" aria-current=\"page\"" if k==cur else ""}><span class="ico" aria-hidden="true">{i}</span>{t}{f"<span class=\"n\">{n}</span>" if n else ""}</a>' for k,i,t,h,n in ITEMS)
    return f'<aside class="side" aria-label="Menu de l\'espace pro">{{{{LOGO_LINK}}}}<span class="tag">Espace pro</span><nav>{a}</nav><span class="sp"></span><div class="who"><span class="av">TE</span><div><b>Ton entreprise</b><small>Prestataire · exemple</small></div></div></aside>'
MN = [('tableau','dashboard','Accueil','pro-tableau.html',''),('calendrier','calendar_month','Calendrier','pro-calendrier.html',''),('props','edit_calendar','Demandes','#','3'),('coupons','sell','Coupons','pro-coupons.html',''),('cadeaux','redeem','Cadeaux','pro-cadeaux.html','')]
def mnav(cur):
    return '<nav class="mnav" aria-label="Menu de l\'espace pro">'+''.join(f'<a href="{h}"{" aria-current=\"page\"" if k==cur else ""}><span class="ico" aria-hidden="true">{i}</span>{t}{f"<span class=\"n\">{n}</span>" if n else ""}</a>' for k,i,t,h,n in MN)+'</nav>'
for src in sorted(here.glob('src-*.html')):
    html = src.read_text()
    html = re.sub(r'\{\{SIDE:(\w+)\}\}', lambda m: side(m.group(1)), html)
    html = re.sub(r'\{\{MNAV:(\w+)\}\}', lambda m: mnav(m.group(1)), html)
    html = (html.replace('{{BASE_CSS}}', base).replace('{{ESP_CSS}}', css).replace('{{HEADER}}', header)
                .replace('{{FOOTER}}', footer).replace('{{LOGO_LINK}}', logo).replace('{{SYMBOL}}', sym))
    head, body = html.split('</style>', 1)
    body = re.sub(r' ([?!:;»%])(?=[\s<])', '\u202f\\1', body).replace('« ', '«\u202f')
    (here/src.name.replace('src-', '')).write_text(head + '</style>' + body)
print('ok')
