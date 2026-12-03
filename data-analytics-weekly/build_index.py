#!/usr/bin/env python3
"""Gera data-analytics-weekly/index.html com a lista de edições (mais recente primeiro).

Cada edição fica numa pasta AAAA-MM-DD com um index.html. O título de cada
edição vem do <h1> da página.

Uso: python build_index.py
"""
import html
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent

items = []
for d in sorted(ROOT.iterdir(), reverse=True):
    if not (d.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.name) and (d / "index.html").exists()):
        continue
    page = (d / "index.html").read_text(errors="ignore")
    titles = re.findall(r"<h1[^>]*>(.*?)</h1>", page, flags=re.S)
    title = re.sub(r"<[^>]+>", " ", titles[-1] if titles else "")
    title = re.sub(r"\s+", " ", title).strip() or "Edição"
    y, m, dd = d.name.split("-")
    items.append((d.name, f"{dd}/{m}/{y}", title))

rows = "\n".join(
    f'<li><a href="{slug}/"><span class="d">{label}</span><b>{html.escape(t)}</b></a></li>'
    for slug, label, t in items
)
latest = f'<a class="go" href="{items[0][0]}/">Ler a edição mais recente →</a>' if items else ""

page = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Data &amp; Analytics Weekly · Edições</title>
<style>
:root{{color-scheme:light}}
body{{margin:0;background:#EDE7DA;color:#0C2E20;font:16px/1.5 Arial,Helvetica,sans-serif}}
.wrap{{max-width:860px;margin:0 auto;padding:40px 20px 60px}}
.top{{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border-bottom:3px solid #0C2E20;padding-bottom:10px}}
h1{{font:700 clamp(44px,9vw,92px)/.9 Georgia,serif;letter-spacing:-.03em;margin:28px 0 6px}}
h1 i{{display:block;font-weight:400;color:#8A6C33}}
p.lede{{max-width:60ch;margin:16px 0 22px}}
.go{{display:inline-block;background:#0C2E20;color:#fff;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:999px}}
.go:hover,.go:focus-visible{{background:#1F7A4D;outline:none}}
.go.ghost{{background:transparent;color:#0C2E20;border:2px solid #0C2E20;padding:10px 18px;margin-left:6px}}
.go.ghost:hover,.go.ghost:focus-visible{{background:#0C2E20;color:#fff}}
h2{{font:700 22px Georgia,serif;margin:40px 0 8px}}
ul{{list-style:none;margin:0;padding:0;border-top:1px solid rgba(12,46,32,.35)}}
li a{{display:grid;grid-template-columns:7.5em 1fr;gap:12px;padding:14px 0;border-bottom:1px solid rgba(12,46,32,.35);text-decoration:none;color:inherit}}
li a:hover b,li a:focus-visible b{{text-decoration:underline;text-decoration-color:#1F7A4D}}
.d{{font:700 16px Georgia,serif;color:#8A6C33}}
b{{font:700 18px Georgia,serif}}
footer{{margin-top:36px;font-size:13px;color:#4A4A4A}}
@media(max-width:520px){{li a{{grid-template-columns:1fr;gap:2px}}}}
</style>
</head>
<body><div class="wrap">
<div class="top">Dados &amp; Analytics · Leitura semanal</div>
<h1>Data &amp; Analytics<i>Weekly</i></h1>
<p class="lede">Notícias, lançamentos, cases e eventos de engenharia de dados, IA, agentes, produtos de dados e data science, explicados de forma didática, com o termo técnico entre parênteses.</p>
{latest} <a class="go ghost" href="fontes/">Catálogo de fontes</a>
<h2>Edições</h2>
<ul>
{rows}
</ul>
<footer>Atualizado em {date.today().strftime('%d/%m/%Y')}.</footer>
</div></body></html>
"""
(ROOT / "index.html").write_text(page)
print(f"index.html gerado com {len(items)} edição(ões).")
