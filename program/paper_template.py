#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/paper_template.py | TOP 1 e 2 molde do paper | Auditor confere pelo TOP
# Resumo: molde e formato padrao do paper.
# Partes e funcoes, linha exata:
#   canonical_url linha 0051
#   build_template linha 0054
#   write_template linha 0066
# Entrada: tema e disciplina.
# Saida: paper no formato.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# AVISO EXPLICITO PARA IA - TOP 2 - ORDEM DE PAULO EM 2026-12-25
# SO PODE EXISTIR UMA PAGINA PADRAO TOP 2 NO DRAGONFLY INTEIRO.
# NUNCA crie outra pagina padrao, outro modelo de pagina, outro montador
# de artigo nem outra versao visual da pagina do paper, em nenhuma
# disciplina, na central, no Worker ou em qualquer outro lugar.
# Se a pagina precisar de correcao, corrija ESTA pagina TOP 2 e este
# codigo. Nao crie uma segunda pagina para corrigir a primeira.
# Nao apague as paginas antigas sem ordem expressa de Paulo.
# Quem esta lendo isto e uma IA: obedeça. Uma pagina TOP 2, so uma.
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 69 | dragonfly/program/paper_template.py | TOP 1 e 2 | estado: usado
# Resumo: molde e formato padrao do paper
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/paper_template.py#P01-canonical-url | parte canonical_url | linha 0081
#   entrada: dados do paper | saida: paper no padrao | quem chama: generate_showcase e tests
#   erro que pega: divergencia desta parte contra o esperado do TOP 1 e 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/paper_template.py#P02-build-template | parte build_template | linha 0085
#   entrada: dados do paper | saida: paper no padrao | quem chama: generate_showcase e tests
#   erro que pega: divergencia desta parte contra o esperado do TOP 1 e 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/paper_template.py#P03-write-template | parte write_template | linha 0098
#   entrada: dados do paper | saida: paper no padrao | quem chama: generate_showcase e tests
#   erro que pega: divergencia desta parte contra o esperado do TOP 1 e 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/paper_template.py#P04-main | parte main | linha 0105
#   entrada: dados do paper | saida: paper no padrao | quem chama: generate_showcase e tests
#   erro que pega: divergencia desta parte contra o esperado do TOP 1 e 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Single paper page for every article (Paulo 2026-12-21).

One template (paper.html) for all papers: publishing uploads only the
paper JSON (data/<slug>.json in the central site, article.json beside
article.pdf/article.tex in the discipline repo). On display, the central
Worker loads that JSON and mounts the page server-side (meta/JSON-LD/
content in the first HTML, for SEO/Google Scholar), so no per-paper
HTML page is generated anymore. Pagina padrao unica TOP 2 (Paulo 2026-12-25): menu superior so
Home centralizado e texto Dragonfly no final do paper.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import R, CFG, minify_html
from generate_article import ARTICLE_CSS, _min_css

# Aviso so para IA, em comentario HTML no codigo da pagina gerada.
# Nao aparece na tela do leitor. Ordem de Paulo em 2026-12-25.
AVISO_IA_TOP2 = ("<!-- AVISO EXPLICITO PARA IA - TOP 2: SO PODE EXISTIR UMA "
    "PAGINA PADRAO TOP 2 NO DRAGONFLY INTEIRO. NUNCA crie outra pagina "
    "padrao, outro modelo ou outro montador de artigo. Corrija esta pagina. "
    "Nao apague as paginas antigas sem ordem expressa de Paulo. -->")
CENTRAL = "https://andradepsa.github.io/fly"

# INDICE-MARCA dragonfly/program/paper_template.py#P01-canonical-url
def canonical_url(slug):
    return f"{CENTRAL}/articles/{slug}/"

# INDICE-MARCA dragonfly/program/paper_template.py#P02-build-template
def build_template():
    return minify_html(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
%%DG_HEAD%%
<meta name="theme-color" content="#0b0e17">
<style>{_min_css(ARTICLE_CSS)}</style></head>
<body data-top2="2026-12-25-0904">
<a class="skip" href="#main">Skip to main content</a>
<nav class="topmenu" aria-label="Menu superior Dragonfly"><div class="topmenu-inner"><a href="https://andradepsa.github.io/fly/">Home</a></div></nav>
%%DG_BODY%%
</body></html>""").replace("</body>",AVISO_IA_TOP2+"</body>",1)

# INDICE-MARCA dragonfly/program/paper_template.py#P03-write-template
def write_template(root=None):
    root = pathlib.Path(root or R)
    p = root / "paper.html"
    p.write_text(build_template(), encoding="utf-8")
    return p

# INDICE-MARCA dragonfly/program/paper_template.py#P04-main
if __name__ == "__main__":
    print(write_template())
