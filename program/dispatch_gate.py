#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/dispatch_gate.py | TOP 14 trava anti-rajada | Auditor confere pelo TOP
# Resumo: trava sincronizacao para nao disparar em rajada.
# Partes e funcoes, linha exata:
#   parse_time linha 0083
#   decide linha 0088
#   api linha 0101
#   main linha 0121
# Entrada: pedido de sincronizacao.
# Saida: libera ou segura disparo.
# Quem chama: publish-articles.yml.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 51 | dragonfly/program/dispatch_gate.py | TOP 14 | estado: usado
# Resumo: trava anti-rajada do sync, 5 minutos
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/dispatch_gate.py#P01-parse-time | parte parse_time | linha 0083
#   entrada: pedido de dispatch | saida: libera ou segura | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/dispatch_gate.py#P02-decide | parte decide | linha 0088
#   entrada: pedido de dispatch | saida: libera ou segura | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/dispatch_gate.py#P03-api | parte api | linha 0101
#   entrada: pedido de dispatch | saida: libera ou segura | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/dispatch_gate.py#P04-main | parte main | linha 0121
#   entrada: pedido de dispatch | saida: libera ou segura | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/dispatch_gate.py#P05-main | parte main | linha 0153
#   entrada: pedido de dispatch | saida: libera ou segura | quem chama: publish-articles.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Trava anti-rajada de dispatch (Paulo, 2026-12-25).

Antes de chamar sync-central/sync-data, olha as rodadas recentes do
workflow destino: se alguma esta esperando/rodando, ou se a mais nova
comecou ha menos de 5 minutos, NAO chama de novo. A proxima publicacao
(ou o schedule de 5 min do sync-data) chama quando a trava liberar.
Sem isso, cada disciplina que publicava disparava os dois syncs e a
rajada gastava o limite diario gratuito (100 mil/dia) da Cloudflare.

Uso: dispatch_gate.py REPO WORKFLOW [--min-interval 300] [--jitter-max 30]
Token em CENTRAL_SYNC_TOKEN. Sempre sai 0: paper ja publicado, aviso
falhando nao pode derrubar a rodada.
"""
import relogio  # relogio unico pasta central, nenhum relogio proprio
import argparse
import datetime
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request

ACTIVE = {"queued", "in_progress", "pending", "waiting", "requested"}


# INDICE-MARCA dragonfly/program/dispatch_gate.py#P01-parse-time
def parse_time(value):
    return datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))


# INDICE-MARCA dragonfly/program/dispatch_gate.py#P02-decide
def decide(runs, now, min_interval):
    """(chamar?, motivo). runs: lista da API, mais nova primeiro."""
    for run in runs:
        if run.get("status") in ACTIVE:
            return False, f"rodada {run.get('id')} {run.get('status')}"
    if runs:
        age = (now - parse_time(runs[0]["created_at"])).total_seconds()
        if age < min_interval:
            return False, f"rodada mais nova ha {int(age)}s (< {min_interval}s)"
    return True, "nenhuma rodada esperando/rodando/recente"


# INDICE-MARCA dragonfly/program/dispatch_gate.py#P03-api
def api(method, url, token, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as exc:
        return exc.code, {}
    except Exception as exc:  # rede fora: nao chama, proxima rodada tenta
        print(f"[trava] erro de rede {exc!r}")
        return 0, {}


# INDICE-MARCA dragonfly/program/dispatch_gate.py#P04-main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("workflow")
    ap.add_argument("--min-interval", type=int, default=300)
    ap.add_argument("--jitter-max", type=int, default=30)
    args = ap.parse_args()
    token = os.environ.get("CENTRAL_SYNC_TOKEN", "")
    if not token:
        print("[trava] NAO CHAMOU: CENTRAL_SYNC_TOKEN vazio")
        return 0
    # Espalha disciplinas que terminam juntas, para nao passarem todas
    # pela trava no mesmo segundo.
    if args.jitter_max > 0:
        time.sleep(random.uniform(0, args.jitter_max))
    base = f"https://api.github.com/repos/{args.repo}/actions/workflows/{args.workflow}"
    code, data = api("GET", f"{base}/runs?per_page=5", token)
    if code != 200:
        print(f"[trava] NAO CHAMOU {args.repo}/{args.workflow}: "
              f"leitura das rodadas http={code}, sem prova nao dispara")
        return 0
    now = relogio.agora_dt()
    call, reason = decide(data.get("workflow_runs", []), now, args.min_interval)
    if not call:
        print(f"[trava] NAO CHAMOU {args.repo}/{args.workflow}: {reason}")
        return 0
    code, _ = api("POST", f"{base}/dispatches", token, {"ref": "main"})
    print(f"[trava] CHAMOU {args.repo}/{args.workflow}: {reason}; http={code}")
    return 0


# INDICE-MARCA dragonfly/program/dispatch_gate.py#P05-main
if __name__ == "__main__":
    sys.exit(main())
