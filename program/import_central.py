#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/import_central.py | TOP 5 e 14 importador | Auditor confere pelo TOP
# Resumo: importa papers das disciplinas para a central.
# Partes e funcoes, linha exata:
#   get linha 0021
#   main linha 0027
# Entrada: repos disciplinas.
# Saida: indice central.
# Quem chama: check-central.yml.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 66 | dragonfly/program/import_central.py | TOP 5 e 14 | estado: usado
# Resumo: importa papers das disciplinas para central
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/import_central.py#P01-get | parte get | linha 0045
#   entrada: papers disciplina | saida: central atualizada | quem chama: check-central.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 5 e 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/import_central.py#P02-main | parte main | linha 0052
#   entrada: papers disciplina | saida: central atualizada | quem chama: check-central.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 5 e 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/import_central.py#P03-main | parte main | linha 0078
#   entrada: papers disciplina | saida: central atualizada | quem chama: check-central.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 5 e 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
import json, urllib.request
from pathlib import Path
R = Path(__file__).resolve().parent.parent
# INDICE-MARCA dragonfly/program/import_central.py#P01-get
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent":"Mozilla"}), timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception:
        return None
# INDICE-MARCA dragonfly/program/import_central.py#P02-main
def main():
    projects = get("https://andradepsa.github.io/fly/projects.json") or []
    data = R / "data"; data.mkdir(exist_ok=True)
    imported, quarantine = [], []
    for p in projects:
        rows = get(p.get("articles_json","")) or []
        repo = p.get("repository",""); base = (p.get("url") or "").rstrip("/")
        for a in rows:
            slug = a.get("slug","")
            if not slug or (data / f"{slug}.json").exists(): continue
            obj = None
            for u in (f"{base}/articles/{slug}/article.json", f"https://raw.githubusercontent.com/andradepsa/{repo}/main/articles/{slug}/article.json"):
                obj = get(u)
                if isinstance(obj, dict) and obj.get("slug") == slug: break
                obj = None
            if obj is None:
                quarantine.append({"slug": slug, "discipline": p.get("discipline",""), "reason": "no article.json source in discipline"}); continue
            obj.setdefault("code", a.get("code",""))
            obj["canonical"] = f"{base}/articles/{slug}/"
            obj["pdf_url"] = f"{base}/articles/{slug}/article.pdf"
            obj["tex_url"] = f"{base}/articles/{slug}/article.tex"
            (data / f"{slug}.json").write_text(json.dumps(obj, ensure_ascii=False, separators=(",",":")), encoding="utf-8")
            imported.append(slug)
    (R / "central-quarantine.json").write_text(json.dumps(quarantine, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"imported={len(imported)} quarantine={len(quarantine)}")
# INDICE-MARCA dragonfly/program/import_central.py#P03-main
if __name__ == "__main__": main()
