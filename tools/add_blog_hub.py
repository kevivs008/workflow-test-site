#!/usr/bin/env python3
"""Adds the Blog hub (/blog, /es/blog, ...) in all six languages and swaps the fifth menu item to "Blog".
Safe to re-run: it rewrites the hub pages and re-applies the menu change.

To add a new article later: create the page like blog/how-to-measure-a-screw-size.html, add it to POSTS below,
re-run this script, add the slug to ORDER in build_sitemap.py and run build_sitemap.py and check_site.py.
"""
import glob, html as H, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BASE = "https://screwchart.com"
LANGS = ["en", "es", "pt", "de", "fr", "ja"]
POSTS = ["how-to-measure-a-screw-size"]  # newest first

T = {  # per language: nav label, title, description, h1, lede, h2, read-more, quick-answer heading, quick-answer text (with {a},{b},{c} link slots), breadcrumb
 "en": dict(nav="Blog", title="Blog: Screw Size Guides and How-Tos",
   desc="Guides on measuring screws, reading size labels and choosing the right drill bit, with inch and metric examples. New how-tos are added over time.",
   h1="Blog", lede="Guides and how-tos on measuring screws, reading size labels and picking the right drill bit.",
   h2="Latest guides", more="Read the guide", qh="Need a quick answer?",
   qt="For a quick answer, use the {a}, the {b} or the {c}.",
   la="screw size lookup", lb="inch and metric charts", lc="drill bit finder"),
 "es": dict(nav="Blog", title="Blog: guías sobre tamaños de tornillos",
   desc="Guías para medir tornillos, leer las etiquetas de tamaño y elegir la broca correcta, con ejemplos en pulgadas y métrico.",
   h1="Blog", lede="Guías y tutoriales para medir tornillos, leer las medidas y elegir la broca adecuada.",
   h2="Últimas guías", more="Leer la guía", qh="¿Necesitas una respuesta rápida?",
   qt="Para una respuesta rápida, usa el {a}, las {b} o el {c}.",
   la="buscador de tamaños", lb="tablas en pulgadas y métrico", lc="buscador de brocas"),
 "pt": dict(nav="Blog", title="Blog: guias sobre tamanhos de parafusos",
   desc="Guias para medir parafusos, ler as medidas e escolher a broca certa, com exemplos em polegadas e métrico.",
   h1="Blog", lede="Guias e tutoriais para medir parafusos, ler as medidas e escolher a broca certa.",
   h2="Últimos guias", more="Ler o guia", qh="Precisa de uma resposta rápida?",
   qt="Para uma resposta rápida, use a {a}, as {b} ou o {c}.",
   la="busca de tamanhos", lb="tabelas em polegadas e métrico", lc="localizador de brocas"),
 "de": dict(nav="Blog", title="Blog: Ratgeber zu Schraubengrößen",
   desc="Anleitungen zum Messen von Schrauben, zum Lesen von Größenangaben und zur Wahl des passenden Bohrers, mit Zoll- und metrischen Beispielen.",
   h1="Blog", lede="Ratgeber und Anleitungen zum Messen von Schrauben, zu Größenangaben und zum passenden Bohrer.",
   h2="Neueste Ratgeber", more="Zum Ratgeber", qh="Brauchst du schnell eine Antwort?",
   qt="Für eine schnelle Antwort nutze die {a}, die {b} oder den {c}.",
   la="Größensuche", lb="Zoll- und metrischen Tabellen", lc="Bohrer-Finder"),
 "fr": dict(nav="Blog", title="Blog : guides sur les tailles de vis",
   desc="Guides pour mesurer les vis, lire les tailles et choisir le bon foret, avec des exemples en pouces et en métrique.",
   h1="Blog", lede="Guides et tutoriels pour mesurer les vis, lire les tailles et choisir le bon foret.",
   h2="Derniers guides", more="Lire le guide", qh="Besoin d’une réponse rapide ?",
   qt="Pour une réponse rapide, utilisez la {a}, les {b} ou le {c}.",
   la="recherche de tailles", lb="tableaux en pouces et en métrique", lc="chercheur de forets"),
 "ja": dict(nav="ブログ", title="ブログ:ねじのサイズに関するガイド",
   desc="ねじの測り方、サイズ表記の読み方、適切なドリル径の選び方を、インチとメートルの例つきで解説します。",
   h1="ブログ", lede="ねじの測り方、サイズ表記の読み方、ドリル径の選び方のガイドです。",
   h2="最新のガイド", more="ガイドを読む", qh="すぐに答えが必要ですか?",
   qt="すぐに答えが必要なときは、{a}、{b}、{c}をご利用ください。",
   la="サイズ検索", lb="インチ・メートルの一覧表", lc="ドリル径検索"),
}
NAMES = {"en": "Screw Size Chart"}

def pre(l): return "" if l == "en" else f"/{l}"
def fp(l, s): return f"{s}.html" if l == "en" else f"{l}/{s}.html"
def rd(p): return open(p, encoding="utf-8").read()
def wr(p, t): open(p, "w", encoding="utf-8", newline="\n").write(t)

# 1. the menu: the fifth item (the article) becomes "Blog" on every page
NAV = re.compile(r'(<nav aria-label="Main">.*?)<a href="(?:/(?:es|pt|de|fr|ja))?/blog(?:/how-to-measure-a-screw-size)?"[^>]*>[^<]*</a></nav>', re.S)
for f in glob.glob("**/*.html", recursive=True):
    h = rd(f)
    l = f.split("/")[0] if f.split("/")[0] in LANGS and "/" in f else "en"
    path = f[:-5]
    if path.endswith("index"): path = path[:-5]
    on_blog = f.endswith("blog.html") or "blog/" in f
    cur = ' aria-current="page"' if f.endswith("blog.html") else (' aria-current="true"' if on_blog else "")
    new = NAV.sub(lambda m: f'{m.group(1)}<a href="{pre(l)}/blog"{cur}>{T[l]["nav"]}</a></nav>', h, count=1)
    if new != h: wr(f, new)

# 2. the hub pages, built from the article page so the head, menu, footer and scripts stay identical
for l in LANGS:
    art = rd(fp(l, "blog/" + POSTS[0]))
    t = T[l]; url = f"{BASE}{pre(l)}/blog"
    h = art
    h = re.sub(r"<title>.*?</title>", lambda m: f"<title>{H.escape(t['title'], quote=False)}</title>", h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{H.escape(t["desc"])}">', h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{H.escape(t["title"])}">', h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{H.escape(t["desc"])}">', h, count=1)
    head, body = h.split("</head>", 1)
    head = head.replace("/blog/" + POSTS[0], "/blog")
    body = body.replace("/blog/" + POSTS[0], "/blog")  # language switcher links
    cards = ""
    for s in POSTS:
        a = rd(fp(l, "blog/" + s))
        title = H.unescape(re.search(r"<h1>(.*?)</h1>", a, re.S).group(1))
        desc = re.search(r'<meta name="description" content="([^"]*)"', a).group(1)
        cards += (f'<article class="post"><h3><a href="{pre(l)}/blog/{s}">{H.escape(title, quote=False)}</a></h3>'
                  f'<p>{desc}</p><span class="more">{t["more"]} &rarr;</span></article>')
    qt = t["qt"].format(a=f'<a href="{pre(l)}/">{t["la"]}</a>', b=f'<a href="{pre(l)}/screw-size-chart">{t["lb"]}</a>', c=f'<a href="{pre(l)}/drill-bit-to-screw-size">{t["lc"]}</a>')
    main = (f'<main><div class="wrap"><h1>{t["h1"]}</h1>\n<p class="lede">{t["lede"]}</p>\n<h2>{t["h2"]}</h2>\n'
            f'<div class="posts">{cards}</div>\n<h2>{t["qh"]}</h2>\n<p>{qt}</p></div></main>')
    body = re.sub(r"<main>.*?</main>", lambda m: main, body, count=1, flags=re.S)
    body = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", body, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)
    import json
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": {"en": "Home", "es": "Inicio", "pt": "Início", "de": "Startseite", "fr": "Accueil", "ja": "ホーム"}[l], "item": BASE + (pre(l) + "/" if l != "en" else "/")},
        {"@type": "ListItem", "position": 2, "name": t["nav"], "item": url}]}
    head += f'\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    out = head + "</head>" + body
    wr(fp(l, "blog"), out)
print("hub pages written:", [fp(l, "blog") for l in LANGS])
