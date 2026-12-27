#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/regenerar_top2.py | TOP 2 e 18 regenerador | Auditor confere pelo TOP
# Resumo: regenera paginas no padrao TOP 2 e corrige DOI.
# Partes e funcoes, linha exata:
#   fix_doi_links linha 0035
#   transform linha 0043
#   check linha 0124
# Entrada: paginas velhas.
# Saida: pagina regenerada.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 78 | dragonfly/program/regenerar_top2.py | TOP 2 e 18 | estado: pontual
# Resumo: regenera paginas padrao TOP 2 e DOI
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/regenerar_top2.py#P01-fix-doi-links | parte fix_doi_links | linha 0065
#   entrada: paginas velhas | saida: pagina nova padrao | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 2 e 18, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/regenerar_top2.py#P02-transform | parte transform | linha 0074
#   entrada: paginas velhas | saida: pagina nova padrao | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 2 e 18, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/regenerar_top2.py#P03-check | parte check | linha 0156
#   entrada: paginas velhas | saida: pagina nova padrao | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 2 e 18, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/regenerar_top2.py#P04-main | parte main | linha 0183
#   entrada: paginas velhas | saida: pagina nova padrao | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 2 e 18, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Regenera paginas antigas no padrao TOP 2 novo (Paulo, 2026-12-25 09:14).
Preserva head/SEO, corpo do artigo, codigo, PDF e LaTeX.
Troca so a casca: menu superior so Home centralizado, botoes diretos,
codigo para a pagina do paper, sem Share/painel, texto Dragonfly no final.
Nao apaga nada. Pagina ja no padrao novo (data-top2) fica intacta, salvo link DOI cortado: corrige so o link (2026-12-25 20:00)."""
import pathlib, re, sys

LINK_FIX_JS = '<script>/* Dragonfly link fix (Paulo 2026-12-27): so links, interface intacta. */\n(function(){var re=/(https?:\\/\\/[^\\s<>"\']+)/g;\ndocument.querySelectorAll(\'.refs li\').forEach(function(li){if(li.firstChild&&li.firstChild.nodeType===3&&!/^\\s/.test(li.firstChild.textContent))li.insertBefore(document.createTextNode(\' \'),li.firstChild);});\nvar w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,{acceptNode:function(n){var p=n.parentElement;if(!p||p.closest(\'a,script,style,code,pre\'))return NodeFilter.FILTER_REJECT;return /https?:\\/\\//.test(n.textContent)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_REJECT;}});\nvar nodes=[];while(w.nextNode())nodes.push(w.currentNode);\nnodes.forEach(function(n){var t=n.textContent,f=document.createDocumentFragment(),last=0,m;re.lastIndex=0;\nwhile((m=re.exec(t))){var url=m[1],trail=\'\';while(url&&/[.,;:!?]$/.test(url)){trail=url.slice(-1)+trail;url=url.slice(0,-1);}\nif(m.index>last)f.appendChild(document.createTextNode(t.slice(last,m.index)));\nvar a=document.createElement(\'a\');a.href=url;a.rel=\'noopener\';a.textContent=url;a.style.overflowWrap=\'anywhere\';f.appendChild(a);\nif(trail)f.appendChild(document.createTextNode(trail));last=m.index+m[1].length;}\nif(last<t.length)f.appendChild(document.createTextNode(t.slice(last)));n.parentNode.replaceChild(f,n);});\ndocument.querySelectorAll(\'a[href^="http"]\').forEach(function(a){a.style.overflowWrap=\'anywhere\';});})();\n</script>'
FOOTER = ("<footer>Dragonfly \u00b7 A science communication website with scientific "
          "articles of 10 to 15 pages, across 14 disciplines, in English "
          "(ORCID 0009-0007-6299-2008). Every article carries one persistent "
          "identifier, its Dragonfly code, with open PDF and LaTeX files.</footer>")
TOPMENU = ('<nav class="topmenu" aria-label="Menu superior Dragonfly">'
           '<div class="topmenu-inner">'
           '<a href="https://andradepsa.github.io/fly/">Home</a></div></nav>')


# INDICE-MARCA dragonfly/program/regenerar_top2.py#P01-fix-doi-links
def fix_doi_links(s):
    # DOI cortado pelo TOP2 antigo: resto do DOI ficou fora do link.
    # Regra TOP2 corrigida: link inteiro, para em espaco ou <.
    def _m(m):
        url=m.group(1)+m.group(3)
        return f'<a href="{url}"{m.group(2)}>{url}</a>'
    return re.sub(r'<a href="(https://doi\.org/[^"]+)"([^>]*)>\1</a>([A-Za-z0-9][A-Za-z0-9._\-/()]*[A-Za-z0-9)])',_m,s)

# INDICE-MARCA dragonfly/program/regenerar_top2.py#P02-transform
def transform(s, repo, slug, style):
    if 'data-top2=' in s:
        fixed=fix_doi_links(s)
        if 'Dragonfly link fix' not in fixed and '</body>' in fixed:
            fixed=fixed.replace('</body>',LINK_FIX_JS+'\n</body>',1)
        return fixed if fixed!=s else None
    head_end = s.find('</head>')
    if head_end < 0:
        raise ValueError('sem head')
    head = s[:head_end]
    # estilo novo no lugar dos estilos antigos
    seen = [0]
    def _style(m):
        seen[0] += 1
        return style if seen[0] == 1 else ''
    head = re.sub(r'<style>.*?</style>', _style, head, flags=re.S)
    if seen[0] == 0:
        head += style
    body = s[head_end:]
    def grab(pat, name, required=True):
        m = re.search(pat, body, re.S)
        if not m and required:
            raise ValueError('sem ' + name)
        return m.group(1) if m else ''
    badges = grab(r'<div class="kicker">(.*?)</div><h1', 'badges')
    h1 = grab(r'(<h1 id="article-title">.*?</h1>)', 'h1')
    byline = grab(r'<p class="byline">(.*?)</p>', 'byline')
    # meta: autor, ORCID, publicado, disciplina (tira contagem de palavras)
    spans = re.findall(r'<span>(.*?)</span>', byline, re.S)
    meta_parts = [spans[0]] if spans else []
    for sp in spans[1:]:
        if 'words' in sp or 'min read' in sp:
            continue
        meta_parts.append(sp)
    journal = re.search(r'<span class="badge">Dragonfly Journal of ([^<]+)</span>', badges)
    discipline = journal.group(1) if journal else ''
    meta = ' \u00b7 '.join(meta_parts)
    if discipline and discipline not in meta:
        meta += ' \u00b7 ' + discipline
    code_m = re.search(r'Dragonfly-[A-Za-z0-9]{12}', s)
    if not code_m:
        raise ValueError('sem codigo')
    code = code_m.group(0)
    paper = f'https://andradepsa.github.io/{repo}/articles/{slug}/'
    # corpo: do abstract ate o fim das referencias (antes de finish/aside/footer)
    start = body.find('<section class="abstract"')
    if start < 0:
        raise ValueError('sem abstract')
    end_candidates = [body.find(x, start) for x in
                      ('<div class="finish">', '</article>', '<aside', '<footer>')]
    end_candidates = [e for e in end_candidates if e > start]
    if not end_candidates:
        raise ValueError('sem fim do corpo')
    core = fix_doi_links(body[start:min(end_candidates)])
    # citacao do painel antigo, se houver
    cite = grab(r'<section class="panel" aria-label="How to cite"><h2>How to cite</h2>'
                r'<p class="citebox">(.*?)</p>', 'cite', required=False)
    if not cite:
        title = re.sub(r'<[^>]+>', '', h1)
        cite = f'{title}. Dragonfly Journal of {discipline}. {code} {paper}'
    cite_html = (f'<section class="cite" aria-label="How to cite"><h2>How to cite</h2>'
                 f'<p class="citebox">{cite}</p></section>')
    new_body = (
        '</head><body data-top2="2026-12-25-0904">'
        '<a class="skip" href="#main">Skip to main content</a>'
        + TOPMENU
        + '<main id="main"><article aria-labelledby="article-title">'
        + f'<nav class="badges" aria-label="Article classification">{badges}</nav>'
        + h1
        + f'<div class="meta">{meta}</div>'
        + '<div class="actions">'
          '<a class="btn primary" href="article.pdf" download '
          'aria-label="Download PDF (10 to 15 pages)">Download PDF</a>'
          '<a class="btn" href="article.tex" download '
          'aria-label="Download LaTeX source">Download LaTeX</a>'
          '<a class="btn" href="https://andradepsa.github.io/fly/">All articles</a></div>'
        + f'<div class="id"><b>Dragonfly code:</b><a href="{paper}">{code}</a></div>'
        + core
        + cite_html + FOOTER + LINK_FIX_JS
        + '</article></main></body></html>\n'
    )
    return head + new_body

# INDICE-MARCA dragonfly/program/regenerar_top2.py#P03-check
def check(old, new, repo, slug):
    errs = []
    code = re.search(r'Dragonfly-[A-Za-z0-9]{12}', old).group(0)
    if code not in new: errs.append('codigo sumiu')
    if 'data-top2=' not in new: errs.append('sem marca top2')
    if new.count('>Home</a>') != 1: errs.append('Home != 1')
    if 'justify-content:center' not in new: errs.append('Home nao centralizado')
    if 'href="article.pdf" download' not in new: errs.append('botao PDF')
    if 'href="article.tex" download' not in new: errs.append('botao LaTeX')
    if '>Share</button>' in new or 'dgShare' in new: errs.append('Share ficou')
    if '<aside' in new or 'class="panel"' in new: errs.append('painel ficou')
    if 'class="topbar"' in new or 'paper-menu' in new: errs.append('menu antigo ficou')
    if new.count('A science communication website') != 1: errs.append('texto final != 1')
    if new.find('A science communication website') < new.find('How to cite'):
        errs.append('texto final nao esta no final')
    for tag in ('<section class="abstract"', '<section class="sec"', 'id="references"'):
        if old.count(tag) != new.count(tag):
            errs.append(f'{tag} {old.count(tag)}->{new.count(tag)}')
    t_old = re.search(r'<title>.*?</title>', old, re.S).group(0)
    if t_old not in new: errs.append('title mudou')
    c_old = re.search(r'<link rel="canonical"[^>]*>', old)
    if c_old and c_old.group(0) not in new: errs.append('canonical mudou')
    if '\u2014' in new.split('<body')[1].split('How to cite')[0] and False:
        errs.append('travessao')
    return errs

# INDICE-MARCA dragonfly/program/regenerar_top2.py#P04-main
if __name__ == '__main__':
    repo, root, style_file = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
    style = pathlib.Path(style_file).read_text(encoding='utf-8')
    n = changed = skipped = 0
    fails = []
    for f in sorted(root.glob('articles/*/index.html')):
        slug = f.parent.name
        s = f.read_text(encoding='utf-8', errors='ignore')
        n += 1
        try:
            new = transform(s, repo, slug, style)
        except Exception as e:
            fails.append(f'{slug}: {e}')
            continue
        if new is None:
            skipped += 1
            continue
        errs = check(s, new, repo, slug)
        if errs:
            fails.append(f'{slug}: {"; ".join(errs)}')
            continue
        f.write_text(new, encoding='utf-8')
        changed += 1
    print(f'{repo}: paginas={n} regeneradas={changed} ja_novas={skipped} falhas={len(fails)}')
    for x in fails[:20]:
        print('FALHA', x)
    sys.exit(1 if fails else 0)
