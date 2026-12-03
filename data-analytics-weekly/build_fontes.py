#!/usr/bin/env python3
"""Gera fontes/index.html a partir de fontes/fontes.csv (catálogo de fontes).

Uso: python build_fontes.py
"""
import csv
import html
import json
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(ROOT / "fontes" / "fontes.csv", encoding="utf-8")))
tipos = Counter(r["tipo"] for r in rows)
resumo = " · ".join(f"{n} {html.escape(t)}" for t, n in tipos.most_common())
data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
opts = "".join(f'<option value="{html.escape(t)}">{html.escape(t)} ({n})</option>' for t, n in tipos.most_common())

page = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Data &amp; Analytics Weekly · Catálogo de fontes</title>
<style>
:root{{color-scheme:light}}
body{{margin:0;background:#EDE7DA;color:#0C2E20;font:16px/1.5 Arial,Helvetica,sans-serif}}
.wrap{{max-width:980px;margin:0 auto;padding:32px 18px 60px}}
.top{{display:flex;justify-content:space-between;gap:12px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border-bottom:3px solid #0C2E20;padding-bottom:10px}}
.top a{{color:#1F7A4D}}
h1{{font:700 clamp(36px,7vw,68px)/.95 Georgia,serif;letter-spacing:-.02em;margin:24px 0 8px}}
p.lede{{max-width:66ch}}
.bar{{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 6px}}
.bar input,.bar select{{font:inherit;padding:9px 12px;border:1px solid rgba(12,46,32,.4);border-radius:999px;background:#fff;color:inherit}}
.bar input{{flex:1 1 220px}}
#n{{font-size:13px;color:#4A4A4A;margin:6px 0 10px}}
table{{width:100%;border-collapse:collapse;font-size:14px}}
th{{text-align:left;font-size:12px;text-transform:uppercase;letter-spacing:.06em;border-bottom:2px solid #0C2E20;padding:8px 6px}}
td{{border-bottom:1px solid rgba(12,46,32,.25);padding:8px 6px;vertical-align:top}}
td a{{color:#0C2E20;font-weight:700}}
td a:hover,td a:focus-visible{{color:#1F7A4D}}
.pill{{display:inline-block;font-size:12px;padding:1px 8px;border-radius:999px;background:#fff;border:1px solid rgba(12,46,32,.25);white-space:nowrap}}
.nt{{color:#4A4A4A;font-size:12px}}
@media(max-width:640px){{thead{{display:none}}tr{{display:block;border-bottom:1px solid rgba(12,46,32,.25);padding:8px 0}}td{{display:inline-block;border:0;padding:2px 6px 2px 0}}td:first-child{{display:block}}}}
</style>
</head>
<body><div class="wrap">
<div class="top"><span>Data &amp; Analytics Weekly</span><a href="../">← Todas as edições</a></div>
<h1>Catálogo de fontes</h1>
<p class="lede">{len(rows)} fontes que a newsletter varre toda semana: portais grandes e médios, imprensa especializada, nichos, newsletters, podcasts, canais e tags de vídeo, em inglês e português. Blogs oficiais são fonte primária e não contam como repercussão no ranking "Mais citadas da semana".</p>
<p class="nt">{resumo}</p>
<div class="bar">
<input id="q" type="search" placeholder="Buscar por nome ou tema" aria-label="Buscar">
<select id="t" aria-label="Tipo"><option value="">Todos os tipos</option>{opts}</select>
<select id="p" aria-label="Porte"><option value="">Qualquer porte</option><option>grande</option><option>médio</option><option>nicho</option></select>
<select id="l" aria-label="Idioma"><option value="">Qualquer idioma</option><option value="pt">Português</option><option value="en">Inglês</option></select>
</div>
<div id="n"></div>
<table><thead><tr><th>Fonte</th><th>Tipo</th><th>Porte</th><th>Tema</th><th>Idioma</th></tr></thead><tbody id="b"></tbody></table>
<p class="nt" style="margin-top:24px">Dados abertos: <a href="fontes.csv">fontes.csv</a>. Atualizado em {date.today().strftime('%d/%m/%Y')}.</p>
</div>
<script>
const D={data};
const $=id=>document.getElementById(id);
const esc=s=>s.replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));
function draw(){{
  const q=$('q').value.toLowerCase(),t=$('t').value,p=$('p').value,l=$('l').value;
  const r=D.filter(x=>(!t||x.tipo===t)&&(!p||x.porte===p)&&(!l||x.idioma===l)&&(!q||(x.nome+' '+x.tema).toLowerCase().includes(q)));
  $('n').textContent=r.length+' de '+D.length+' fontes';
  $('b').innerHTML=r.map(x=>'<tr><td><a href="'+esc(x.url)+'" rel="noopener">'+esc(x.nome)+'</a>'+(x.nota?'<div class="nt">'+esc(x.nota)+'</div>':'')+'</td><td><span class="pill">'+esc(x.tipo)+'</span></td><td>'+esc(x.porte)+'</td><td>'+esc(x.tema)+'</td><td>'+esc(x.idioma)+'</td></tr>').join('');
}}
['q','t','p','l'].forEach(id=>$(id).addEventListener('input',draw));draw();
</script>
</body></html>
"""
(ROOT / "fontes" / "index.html").write_text(page, encoding="utf-8")
print(f"fontes/index.html gerado com {len(rows)} fontes.")
