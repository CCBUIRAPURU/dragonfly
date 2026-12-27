#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/regenerar_botoes.py | TOP 18 corretor | Auditor confere pelo TOP
# Resumo: regenera botoes PDF e LaTeX diretos.
# Partes e funcoes, linha exata:
#   fix_doi_links linha 0023
# Entrada: paginas publicadas.
# Saida: botao direto.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 77 | dragonfly/program/regenerar_botoes.py | TOP 18 apoio | estado: pontual, provavel velho apos TOP 18
# Resumo: regenera botoes PDF e LaTeX diretos
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/regenerar_botoes.py#P01-fix-doi-links | parte fix_doi_links | linha 0035
#   entrada: paginas velhas | saida: botoes corrigidos | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 18 apoio, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Regenera botoes/codigo nas paginas antigas (Paulo 2026-12-25 01:27).
Mesma saida do gerador corrigido: PDF/LaTeX direto article.pdf/article.tex
com download, codigo identificador para a pagina do paper na disciplina.
Corrige tambem link DOI cortado (2026-12-25 20:00). Nao recompila PDF/LaTeX, nao muda padrao nem codigo."""
import pathlib, re, sys

# INDICE-MARCA dragonfly/program/regenerar_botoes.py#P01-fix-doi-links
def fix_doi_links(s):
    # DOI cortado pelo TOP2 antigo: resto fora do link. Link inteiro.
    def _m(m):
        url=m.group(1)+m.group(3)
        return f'<a href="{url}"{m.group(2)}>{url}</a>'
    return re.sub(r'<a href="(https://doi\.org/[^"]+)"([^>]*)>\1</a>([A-Za-z0-9][A-Za-z0-9._\-/()]*[A-Za-z0-9)])',_m,s)

repo = sys.argv[1]  # ex dragonfly-portuguese
root = pathlib.Path(sys.argv[2])
n = changed = 0
for f in sorted(root.glob("articles/*/index.html")):
    slug = f.parent.name
    paper = f"https://andradepsa.github.io/{repo}/articles/{slug}/"
    s = f.read_text(encoding="utf-8", errors="ignore")
    orig = s
    s = re.sub(r'href="https://d-fly\.pages\.dev/download\?[^"]*file=pdf[^"]*"',
               'href="article.pdf" download', s)
    s = re.sub(r'href="https://d-fly\.pages\.dev/download\?[^"]*file=tex[^"]*"',
               'href="article.tex" download', s)
    s = re.sub(r'https://d-fly\.pages\.dev/r/Dragonfly-[A-Za-z0-9]+', paper, s)
    s = fix_doi_links(s)
    n += 1
    if s != orig:
        f.write_text(s, encoding="utf-8"); changed += 1
print(f"{repo}: paginas={n} corrigidas={changed}")
