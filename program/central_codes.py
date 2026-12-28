#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/central_codes.py | TOP 4 e 23 codigos | Auditor confere pelo TOP
# Resumo: registra codigo identificador das atividades e papers na central.
# Partes e funcoes, linha exata:
#   url_paper linha 0099
#   codigo linha 0107
#   eh_atividade linha 0114
#   atividades linha 0118
#   papers linha 0125
#   cadastrar linha 0144
#   main linha 0167
# Entrada: artigos e atividades.
# Saida: mapa de codigos atualizado.
# Quem chama: central-codes.yml.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 46 | dragonfly/program/central_codes.py | TOP 4 e 23 | estado: usado
# Resumo: registra codigo de atividades e papers
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/central_codes.py#P01-url-paper | parte url_paper | linha 0099
#   entrada: URL exata | saida: codigo Dragonfly e mapa | quem chama: central-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 4 e 23, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/central_codes.py#P02-codigo | parte codigo | linha 0107
#   entrada: URL exata | saida: codigo Dragonfly e mapa | quem chama: central-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 4 e 23, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/central_codes.py#P03-eh-atividade | parte eh_atividade | linha 0114
#   entrada: URL exata | saida: codigo Dragonfly e mapa | quem chama: central-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 4 e 23, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/central_codes.py#P04-atividades | parte atividades | linha 0118
#   entrada: URL exata | saida: codigo Dragonfly e mapa | quem chama: central-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 4 e 23, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/central_codes.py#P05-papers | parte papers | linha 0125
#   entrada: URL exata | saida: codigo Dragonfly e mapa | quem chama: central-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 4 e 23, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/central_codes.py#P06-cadastrar | parte cadastrar | linha 0144
#   entrada: URL exata | saida: codigo Dragonfly e mapa | quem chama: central-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 4 e 23, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/central_codes.py#P07-main | parte main | linha 0167
#   entrada: URL exata | saida: codigo Dragonfly e mapa | quem chama: central-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 4 e 23, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/central_codes.py#P08-main | parte main | linha 0209
#   entrada: URL exata | saida: codigo Dragonfly e mapa | quem chama: central-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 4 e 23, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Sentinela dos codigos: Central de Estudos + papers Dragonfly.

Um programa so, rodando a cada 5 minutos (Paulo 2026-12-21):
1) Atividades da Central: pega a URL de cada atividade no sitemap, gera o
   codigo deterministico (mesma URL = mesmo codigo) e cadastra nos mapas
   que o resolvedor ja le (resolver-map.json + resolve-map.json).
2) Papers: le o JSON de cada paper em data/<slug>.json (a pagina unica do
   Pages e montada desse JSON), confere o identificador que esta no JSON:
   se falta cadastro, cadastra apontando para a pagina da disciplina;
   se o codigo estiver cadastrado para outro endereco, aponta o erro e
   NAO mexe no cadastro (registro e precioso, nunca apagar nem mover).
Sem apagar nenhum registro existente. Idempotente: rodar de novo nao muda
nada. So atividades: slug trilha-* (nao trilhas*) ou *-no-enem.
Uso: python3 program/central_codes.py [--limit N] [--check]
"""
import hashlib, json, re, sys, urllib.request
from pathlib import Path

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
BASE = "https://www.matematico10.com.br/projetos/B/"
SITEMAP = "https://www.matematico10.com.br/sitemap.xml"
DISC = {"Mathematics":"mathematics","Portuguese":"portuguese","English":"english","Chemistry":"chemistry","Physics":"physics","History":"history","Geography":"geography","Biology":"biology","Philosophy":"philosophy","Sociology":"sociology","Literature":"literature","General Knowledge":"general-knowledge","Computer Science":"computer-science","Game":"game"}
# INDICE-MARCA dragonfly/program/central_codes.py#P01-url-paper
def url_paper(d, slug):
    pdf = str(d.get("pdf_url") or "")
    if "/articles/" in pdf: return pdf.split("/article.pdf")[0] + "/"
    m = DISC.get(d.get("discipline"))
    return f"https://andradepsa.github.io/dragonfly-{m}/articles/{slug}/" if m else ""
ROOT = Path(__file__).resolve().parent.parent

# INDICE-MARCA dragonfly/program/central_codes.py#P02-codigo
def codigo(url):
    n = int.from_bytes(hashlib.sha256(url.encode()).digest()[:8], "big"); s = ""
    for _ in range(12):
        s = A[n % 62] + s; n //= 62
    return "Dragonfly-" + s

# INDICE-MARCA dragonfly/program/central_codes.py#P03-eh-atividade
def eh_atividade(slug):
    return (slug.startswith("trilha-") or slug.endswith("-no-enem")) and "/" not in slug

# INDICE-MARCA dragonfly/program/central_codes.py#P04-atividades
def atividades():
    req = urllib.request.Request(SITEMAP, headers={"User-Agent": "Mozilla/5.0"})
    xml = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
    urls = sorted(set(re.findall(r"<loc>(" + re.escape(BASE) + r"[^<]+)</loc>", xml)))
    return [u for u in urls if eh_atividade(u[len(BASE):].strip("/"))]

# INDICE-MARCA dragonfly/program/central_codes.py#P05-papers
def papers():
    """(codigo, url_central, titulo, disciplina) de cada JSON em data/."""
    out = []
    for f in sorted((ROOT / "data").glob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        cod = str(d.get("code") or d.get("identifier") or "")
        slug = str(d.get("slug") or f.stem)
        if not re.fullmatch(r"Dragonfly-[A-Za-z0-9]{12}", cod):
            out.append((cod, url_paper(d, slug), d.get("title") or slug,
                        d.get("discipline") or ""))
            continue
        out.append((cod, url_paper(d, slug), d.get("title") or slug,
                    d.get("discipline") or ""))
    return out

# INDICE-MARCA dragonfly/program/central_codes.py#P06-cadastrar
def cadastrar(rmap, amap, cod, url, titulo, disciplina, erros):
    """Cadastra se falta; se ja esta certo, nao mexe; se esta errado, erro."""
    k = cod[10:] if cod.startswith("Dragonfly-") else cod
    if not re.fullmatch(r"[A-Za-z0-9]{12}", k):
        erros.append(f"identificador malformado no JSON: {cod!r} ({url})")
        return "erro"
    if k in rmap and rmap[k] != url:
        # Correcao TOP 20/Auditor 21 (2026-12-27): destino fly/articles da
        # 404; mesmo codigo, mesmo slug, so troca para a pagina da disciplina.
        if url and rmap[k] == "https://andradepsa.github.io/fly/articles/" + url.rstrip("/").split("/")[-1] + "/":
            rmap[k] = url
            if k in amap and isinstance(amap[k], dict): amap[k]["url"] = url
            return "novo"
        erros.append(f"{cod} cadastrado para {rmap[k]}, mas o certo e {url}")
        return "erro"
    if k in rmap and k in amap:
        return "ja"
    rmap[k] = url
    amap.setdefault(k, {"code": k, "title": titulo,
                        "discipline": disciplina, "url": url})
    return "novo"

# INDICE-MARCA dragonfly/program/central_codes.py#P07-main
def main():
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 0
    check = "--check" in sys.argv
    urls = atividades()
    if limit: urls = urls[:limit]
    rmap = json.loads((ROOT / "resolver-map.json").read_text())
    amap = json.loads((ROOT / "resolve-map.json").read_text())
    antes = (len(rmap), len(amap)); erros = []
    novos = ja = 0
    for u in urls:
        r = cadastrar(rmap, amap, codigo(u), u,
                      u.rstrip("/").split("/")[-1].replace("-", " "),
                      "Central de Estudos", erros)
        novos += r == "novo"; ja += r == "ja"
    p_novos = p_ja = 0; lista = papers()
    for cod, url, titulo, disciplina in lista:
        r = cadastrar(rmap, amap, cod, url, titulo, disciplina, erros)
        p_novos += r == "novo"; p_ja += r == "ja"
    # Lacuna 1 (2026-12-27): codigo so no resolver-map nao resolve, pois o
    # resolvedor le so resolve-map.json. Copia os faltantes, sem apagar nada.
    sincronizados = 0
    for k, url in rmap.items():
        if k not in amap:
            titulo = url.rstrip("/").split("/")[-1].replace("-", " ").replace(".html", "") or url
            disciplina = "Central de Estudos" if "matematico10.com.br" in url else "Projeto"
            amap[k] = {"code": k, "title": titulo, "discipline": disciplina, "url": url}
            sincronizados += 1
    print(f"sincronizados_resolver_para_resolve={sincronizados} mapas {len(rmap)}/{len(amap)}")
    print(f"atividades={len(urls)} novos={novos} ja_registrados={ja} "
          f"papers={len(lista)} papers_novos={p_novos} papers_ja={p_ja} "
          f"erros={len(erros)} mapas {antes[0]}/{antes[1]} -> {len(rmap)}/{len(amap)}")
    for e in erros[:20]:
        print("ERRO:", e)
    if check:
        print("check: nada gravado"); return 1 if erros else 0
    (ROOT / "resolver-map.json").write_text(json.dumps(rmap, ensure_ascii=False, separators=(",", ":")))
    (ROOT / "resolve-map.json").write_text(json.dumps(amap, ensure_ascii=False, separators=(",", ":")))
    # Erro de identificador fica gritado no log, mas nao bloqueia o cadastro
    # dos corretos nem o commit dos mapas.
    return 0

# INDICE-MARCA dragonfly/program/central_codes.py#P08-main
if __name__ == "__main__":
    sys.exit(main())
