"""Arma index.html (un solo archivo) desde la plantilla, los datos y los logos oficiales.

Uso, desde la raíz del repo:  python -I fuente/build.py
"""
import base64, os

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)

html = open(os.path.join(AQUI, 'template.html'), encoding='utf-8').read()
for k in ('aids_light', 'aids_dark', 'gaa_light', 'gaa_dark'):
    png = open(os.path.join(AQUI, 'logos', k + '.png'), 'rb').read()
    html = html.replace('{{LOGO_%s}}' % k, 'data:image/png;base64,' + base64.b64encode(png).decode())
html = html.replace('{{DATA}}', open(os.path.join(AQUI, 'datos', 'data_panel.json'), encoding='utf-8').read())
# Uso interno: que los buscadores no lo indexen.
html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
assert '{{' not in html, 'quedó un marcador sin reemplazar'
open(os.path.join(RAIZ, 'index.html'), 'w', encoding='utf-8').write(html)
print('index.html listo:', len(html.encode('utf-8')) // 1024, 'KB')
