#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/export_codes.py | TOP 8 backup de codigos | Auditor confere pelo TOP
# Resumo: exporta copia de seguranca dos codigos.
# Partes e funcoes, linha exata:
#   load linha 0037
#   main linha 0048
# Entrada: mapas de codigos.
# Saida: url-registry.json.
# Quem chama: backup-codes.yml.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 55 | dragonfly/program/export_codes.py | TOP 8 | estado: usado
# Resumo: exporta copia de seguranca dos codigos
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/export_codes.py#P01-load | parte load | linha 0061
#   entrada: mapa de codigos | saida: arquivo backup | quem chama: backup-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 8, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/export_codes.py#P02-main | parte main | linha 0073
#   entrada: mapa de codigos | saida: arquivo backup | quem chama: backup-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 8, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/export_codes.py#P03-main | parte main | linha 0093
#   entrada: mapa de codigos | saida: arquivo backup | quem chama: backup-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 8, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Back up the live URL registry to GitHub (Paulo 2026-12-21).

The live code<->URL registry runs in the site's D1 database, because writing
to GitHub from the public page would need a secret token in the browser,
which must never happen. This program downloads the public export
(public resolve-map.json: code, URL, title, discipline; no personal data) and writes url-registry.json next to the
other registries, ready to commit to andradepsa/dragonfly as the backup.

Usage: python3 program/export_codes.py [--from-file export.json]
"""
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPORT_URL = "https://andradepsa.github.io/dragonfly/resolve-map.json"


# INDICE-MARCA dragonfly/program/export_codes.py#P01-load
def load(source: str | None) -> dict:
    if source:
        return json.loads(Path(source).read_text(encoding="utf-8"))
    req = urllib.request.Request(EXPORT_URL, headers={"user-agent": "Dragonfly registry backup"})
    with urllib.request.urlopen(req, timeout=30) as res:  # noqa: S310 - fixed https URL
        data=json.loads(res.read().decode("utf-8"))
    if isinstance(data,dict) and "codes" not in data:
        data={"codes":[{"code":"Dragonfly-"+k,"url":v.get("url",""),"title":v.get("title",""),"discipline":v.get("discipline","")} for k,v in data.items() if isinstance(v,dict)]}
    return data


# INDICE-MARCA dragonfly/program/export_codes.py#P02-main
def main() -> int:
    source = None
    if "--from-file" in sys.argv:
        source = sys.argv[sys.argv.index("--from-file") + 1]
    data = load(source)
    codes = sorted(data.get("codes", []), key=lambda c: (c.get("created_at", ""), c.get("code", "")))
    for entry in codes:
        if not str(entry.get("code", "")).startswith("Dragonfly-") or not str(
            entry.get("url", "")
        ).startswith("https://"):
            raise SystemExit(f"refusing suspicious registry entry: {entry!r}")
    out = {"count": len(codes), "codes": codes}
    (ROOT / "url-registry.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    print(f"url-registry.json: {len(codes)} registered URL(s) backed up")
    return 0


# INDICE-MARCA dragonfly/program/export_codes.py#P03-main
if __name__ == "__main__":
    raise SystemExit(main())
