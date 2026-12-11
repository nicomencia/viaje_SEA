#!/usr/bin/env python3
"""Ordena y renumera la lista de docs/equipaje.html.

Dentro de cada tabla de la sección "La lista", deja las filas en este orden
(estable, sin cambiar el orden relativo dentro de cada grupo):
  1. Tengo                          -> tag t-no
  2. Comprar antes de salir         -> tag t-si (Comprar, Preparar, Probar, Médica)
  3. Comprar por el camino          -> tag t-alli (el nombre del sitio: Japón, Filipinas...)
Después renumera todas las filas de la lista de 1 a N.

Los contadores de los encabezados ("DORMIR · 5") son unidades, no filas:
se actualizan a mano.

Uso: python3 scripts/sort_equipaje.py [ruta]   (por defecto docs/equipaje.html)
"""
import re, sys, pathlib

RANK = {'t-no': 0, 't-si': 1, 't-alli': 2}
path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / 'docs' / 'equipaje.html')
s = path.read_text(encoding='utf-8')

sec = s.index('<h2>La lista</h2>')
end = s.index('</section>', sec)
body = s[sec:end]

row_re = re.compile(r'<tr><td class="num">\d+</td>.*?</tr>')

def rank(row):
    m = re.search(r'class="tag (t-[a-z]+)"', row)
    if not m or m.group(1) not in RANK:
        sys.exit(f'Fila sin etiqueta conocida: {row[:120]}')
    return RANK[m.group(1)]

def sort_table(m):
    t = m.group(0)
    rows = row_re.findall(t)
    if not rows:
        return t
    srt = sorted(rows, key=rank)  # sorted() es estable
    it = iter(srt)
    return row_re.sub(lambda _: next(it), t)

body = re.sub(r'<table class="ck">.*?</table>', sort_table, body, flags=re.S)

n = 0
def renum(m):
    global n
    n += 1
    return f'<tr><td class="num">{n}</td>'
body = re.sub(r'<tr><td class="num">\d+</td>', renum, body)

path.write_text(s[:sec] + body + s[end:], encoding='utf-8')
print(n)
