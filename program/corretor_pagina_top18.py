#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/corretor_pagina_top18.py | TOP 18 corretor de pagina | Auditor confere pelo TOP
# Resumo: corrige pagina velha regenerando no padrao certo.
# Partes e funcoes, linha exata:
#   fix_doi_links linha 0034
#   guard linha 0040
#   main linha 0049
# Entrada: paginas publicadas.
# Saida: pagina corrigida.
# Quem chama: corretor-pagina-top18.yml.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 50 | dragonfly/program/corretor_pagina_top18.py | TOP 18 | estado: usado
# Resumo: corrige pagina velha regenerando
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/corretor_pagina_top18.py#P01-fix-doi-links | parte fix_doi_links | linha 0064
#   entrada: pagina DOI cortado | saida: pagina corrigida | quem chama: corretor-pagina-top18.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 18, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/corretor_pagina_top18.py#P02-guard | parte guard | linha 0079
#   entrada: pagina DOI cortado | saida: pagina corrigida | quem chama: corretor-pagina-top18.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 18, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/corretor_pagina_top18.py#P03-main | parte main | linha 0091
#   entrada: pagina DOI cortado | saida: pagina corrigida | quem chama: corretor-pagina-top18.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 18, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/corretor_pagina_top18.py#P04-main | parte main | linha 0125
#   entrada: pagina DOI cortado | saida: pagina corrigida | quem chama: corretor-pagina-top18.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 18, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""TOP 18 corretor automatico de pagina (Paulo, 2026-12-27).

Separado do reenvio/refunil, que segue desativado. Corrige so erro de
pagina ja publicada: link DOI cortado pelo gerador antigo, com o resto
do DOI fora do link. Nao muda padrao, menu, rodape, codigo, JSON, PDF
nem LaTeX. Nao exclui paper. Erro de pagina nao e erro de qualidade.
Uso: corretor_pagina_top18.py --root repo --limite 200 [--slug slug]
Limite = maximo de paginas corrigidas nesta rodada (lote discreto).
"""
import argparse, pathlib, re, sys

DOI_CUT = re.compile(
    r'<a href="(https://doi\.org/[^"]+)"([^>]*)>\1</a>'
    r'([A-Za-z0-9][A-Za-z0-9._\-/():;]*[A-Za-z0-9)])')

# INDICE-MARCA dragonfly/program/corretor_pagina_top18.py#P01-fix-doi-links
def fix_doi_links(s, slug=""):
    def _m(m):
        url = m.group(1) + m.group(3)
        return f'<a href="{url}"{m.group(2)}>{url}</a>'
    s = DOI_CUT.sub(_m, s)
    # Link velho fly/articles/<slug>/ da 404: trocar pela pagina da
    # disciplina, achada no link direto do PDF da propria pagina.
    if slug:
        m = re.search(r"https://andradepsa\.github\.io/(dragonfly-[a-z-]+)/articles/" + re.escape(slug) + r"/article\.pdf", s)
        if m:
            s = s.replace("https://andradepsa.github.io/fly/articles/" + slug + "/",
                          "https://andradepsa.github.io/" + m.group(1) + "/articles/" + slug + "/")
    return s

# INDICE-MARCA dragonfly/program/corretor_pagina_top18.py#P02-guard
def guard(old, new):
    # So o link DOI pode mudar: codigo, menu Home e rodape intactos.
    for pat in (r'Dragonfly-[A-Za-z0-9]{12}', r'>Home</a>', r'<footer', r'article\.pdf', r'article\.tex'):
        if len(re.findall(pat, old)) != len(re.findall(pat, new)):
            return f'guard: {pat} mudou'
    if DOI_CUT.search(new):
        return 'guard: DOI cortado restou'
    if 'fly/articles/' in new:
        return 'guard: link fly/articles restou'
    return ''

# INDICE-MARCA dragonfly/program/corretor_pagina_top18.py#P03-main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.')
    ap.add_argument('--limite', type=int, default=200)
    ap.add_argument('--slug', default='')
    a = ap.parse_args()
    root = pathlib.Path(a.root)
    files = sorted(root.glob('articles/*/index.html'))
    if a.slug:
        files = [f for f in files if f.parent.name == a.slug]
    scanned = changed = remaining = 0
    fails = []
    for f in files:
        scanned += 1
        s = f.read_text(encoding='utf-8', errors='ignore')
        new = fix_doi_links(s, f.parent.name)
        if new == s:
            continue
        if changed >= a.limite:
            remaining += 1
            continue
        err = guard(s, new)
        if err:
            fails.append(f'{f.parent.name}: {err}')
            continue
        f.write_text(new, encoding='utf-8')
        changed += 1
        print('CORRIGIDA', f.parent.name)
    print(f'TOP18 paginas={scanned} corrigidas={changed} restantes_com_erro={remaining} falhas={len(fails)}')
    for x in fails[:20]:
        print('FALHA', x)
    return 1 if fails else 0

# INDICE-MARCA dragonfly/program/corretor_pagina_top18.py#P04-main
if __name__ == '__main__':
    sys.exit(main())
