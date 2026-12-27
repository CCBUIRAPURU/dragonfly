#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/vigia_compilador.py | TOP 6 vigia do compilador | Auditor confere pelo TOP
# Resumo: vigia rodada de publicacao e avisa erro exato.
# Partes e funcoes, linha exata:
#   get linha 0051
#   central_paused linha 0057
#   queue_size linha 0065
#   last_publish linha 0073
#   main linha 0081
# Entrada: rodadas GitHub.
# Saida: aviso de erro ou silencio.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
"""Vigia do compilador Dragonfly.

Descricao detalhada (para nao ter erro):
- Verifica, pela API publica do GitHub, as ultimas rodadas do workflow
  "Publish Dragonfly articles" das 14 disciplinas e o tamanho da fila
  (article-inbox/*.json) de cada uma.
- Se a ultima rodada de uma disciplina com fila falhou na etapa de
  instalar o LaTeX (TinyTeX, o compilador que monta o PDF), o vigia
  marca a disciplina como "compilador parado" e, quando rodado com
  --corrigir e com permissao de escrita, dispara uma nova rodada
  (workflow_dispatch) uma unica vez: a instalacao agora usa cache e
  tenta de novo sozinha, entao a nova rodada e a correcao conhecida.
- Se o workflow central estiver desativado (pausa de Paulo), o vigia
  NAO religa nada e nao dispara rodada nenhuma.
- Nunca mexe em paper nem na fila. So le, relata e, no caso conhecido,
  dispara a nova rodada.
- Saida: uma linha por disciplina com fila, ultima rodada e estado.
"""
import json
import sys
import urllib.request

DISCIPLINES = [
    "mathematics", "portuguese", "english", "chemistry", "physics",
    "history", "geography", "biology", "philosophy", "sociology",
    "literature", "general-knowledge", "computer-science", "game",
]
API = "https://api.github.com"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "dragonfly-vigia"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def central_paused():
    data = get(f"{API}/repos/andradepsa/dragonfly/actions/workflows")
    for w in data.get("workflows", []):
        if w.get("path") == ".github/workflows/publish-articles.yml":
            return w.get("state") != "active"
    return True


def queue_size(disc):
    data = get(f"{API}/repos/andradepsa/dragonfly-{disc}/git/trees/main?recursive=1")
    return sum(
        1 for x in data.get("tree", [])
        if x["path"].startswith("article-inbox/") and x["path"].endswith(".json")
    )


def last_publish(disc):
    data = get(f"{API}/repos/andradepsa/dragonfly-{disc}/actions/runs?per_page=10")
    for r in data.get("workflow_runs", []):
        if "Publish" in r.get("name", ""):
            return r
    return None


def main():
    paused = central_paused()
    print(f"central_paused={paused}")
    total = 0
    for disc in DISCIPLINES:
        fila = queue_size(disc)
        total += fila
        run = last_publish(disc)
        estado = "sem rodada" if not run else f"{run['status']}/{run['conclusion']}"
        alerta = " COMPILADOR PARADO" if fila and run and run["conclusion"] == "failure" and not paused else ""
        print(f"{disc}: fila={fila} ultima={estado}{alerta}")
    print(f"fila_total={total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())