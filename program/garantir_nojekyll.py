#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/garantir_nojekyll.py | TOP 12 publicador | Auditor confere pelo TOP
# Resumo: garante .nojekyll nas pastas para pagina nao dar 404.
# Partes e funcoes, linha exata:
#   request linha 0117
#   has_nojekyll linha 0134
#   create_nojekyll linha 0141
#   run linha 0154
#   self_test linha 0178
#   main linha 0204
# Entrada: repos das disciplinas e central.
# Saida: .nojekyll presente.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 58 | dragonfly/program/garantir_nojekyll.py | TOP 12 | estado: usado pontual, falta agendamento e registro
# Resumo: garante .nojekyll nas pastas
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P01-request | parte request | linha 0117
#   entrada: lista de repos | saida: arquivo .nojekyll | quem chama: manual, sem workflow periodico provado
#   erro que pega: divergencia desta parte contra o esperado do TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P02-has-nojekyll | parte has_nojekyll | linha 0134
#   entrada: lista de repos | saida: arquivo .nojekyll | quem chama: manual, sem workflow periodico provado
#   erro que pega: divergencia desta parte contra o esperado do TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P03-create-nojekyll | parte create_nojekyll | linha 0141
#   entrada: lista de repos | saida: arquivo .nojekyll | quem chama: manual, sem workflow periodico provado
#   erro que pega: divergencia desta parte contra o esperado do TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P04-run | parte run | linha 0154
#   entrada: lista de repos | saida: arquivo .nojekyll | quem chama: manual, sem workflow periodico provado
#   erro que pega: divergencia desta parte contra o esperado do TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P05-self-test | parte self_test | linha 0178
#   entrada: lista de repos | saida: arquivo .nojekyll | quem chama: manual, sem workflow periodico provado
#   erro que pega: divergencia desta parte contra o esperado do TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P06-main | parte main | linha 0204
#   entrada: lista de repos | saida: arquivo .nojekyll | quem chama: manual, sem workflow periodico provado
#   erro que pega: divergencia desta parte contra o esperado do TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P07-main | parte main | linha 0219
#   entrada: lista de repos | saida: arquivo .nojekyll | quem chama: manual, sem workflow periodico provado
#   erro que pega: divergencia desta parte contra o esperado do TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Garante .nojekyll no central, no fly e nas 14 disciplinas Dragonfly.

Sem .nojekyll o GitHub Pages roda Jekyll no repo gigante, atrasa ou
nao publica, e artigo ja no repo responde 404 (caso last-swap Game e
antikythera History, 2026-12-26).

Uso:
  python3 program/garantir_nojekyll.py            # confere e corrige faltantes
  python3 program/garantir_nojekyll.py --check    # so confere, sai 1 se faltar
  python3 program/garantir_nojekyll.py --self-test

Correcao usa a API de conteudo do GitHub com GITHUB_TOKEN (Actions ou
ambiente). Sem token, --check le repos publicos; corrigir exige token
com escrita nos repos. Um commit por repo corrigido, nada duplicado:
repo que ja tem .nojekyll nao e tocado.
"""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request

OWNER = "andradepsa"
REPOS = [
    "dragonfly",  # central
    "fly",
    "dragonfly-mathematics",
    "dragonfly-portuguese",
    "dragonfly-english",
    "dragonfly-chemistry",
    "dragonfly-physics",
    "dragonfly-history",
    "dragonfly-geography",
    "dragonfly-biology",
    "dragonfly-philosophy",
    "dragonfly-sociology",
    "dragonfly-literature",
    "dragonfly-general-knowledge",
    "dragonfly-computer-science",
    "dragonfly-game",
]
PATH = ".nojekyll"
API = "https://api.github.com"


# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P01-request
def request(method, url, token, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, {}


# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P02-has-nojekyll
def has_nojekyll(repo, token, transport=request):
    status, _ = transport(
        "GET", f"{API}/repos/{OWNER}/{repo}/contents/{PATH}", token)
    return status == 200


# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P03-create-nojekyll
def create_nojekyll(repo, token, transport=request):
    payload = {
        "message": "fix: add .nojekyll so GitHub Pages serves files directly",
        "content": base64.b64encode(b"\n").decode(),
        "branch": "main",
    }
    status, body = transport(
        "PUT", f"{API}/repos/{OWNER}/{repo}/contents/{PATH}", token, payload)
    commit = (body.get("commit") or {}).get("sha", "")
    return status in (200, 201), commit


# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P04-run
def run(token, check_only=False, transport=request):
    ok, fixed, missing, failed = [], [], [], []
    for repo in REPOS:
        if has_nojekyll(repo, token, transport):
            ok.append(repo)
            print(f"OK      {repo}")
            continue
        if check_only:
            missing.append(repo)
            print(f"FALTA   {repo}")
            continue
        done, commit = create_nojekyll(repo, token, transport)
        if done:
            fixed.append(repo)
            print(f"CORRIGI {repo} commit {commit[:12]}")
        else:
            failed.append(repo)
            print(f"FALHOU  {repo} (token sem escrita?)")
    print(f"total {len(REPOS)} ok {len(ok)} corrigidos {len(fixed)} "
          f"faltando {len(missing)} falhou {len(failed)}")
    return 1 if (missing or failed) else 0


# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P05-self-test
def self_test():
    state = {r: True for r in REPOS}
    state["fly"] = False
    state["dragonfly-game"] = False
    created = []

    def fake(method, url, token, payload=None):
        repo = url.split("/repos/")[1].split("/")[1]
        if method == "GET":
            return (200, {}) if state[repo] else (404, {})
        state[repo] = True
        created.append(repo)
        return 201, {"commit": {"sha": "abc123def456"}}

    assert run("x", transport=fake) == 0
    assert created == ["fly", "dragonfly-game"], created
    created.clear()
    assert run("x", transport=fake) == 0  # segunda rodada: nada a fazer
    assert created == []
    state["dragonfly"] = False
    assert run("x", check_only=True, transport=fake) == 1
    print("self-test verde: corrige faltante, nao duplica, check acusa")
    return 0


# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P06-main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    token = os.environ.get("GITHUB_TOKEN", "")
    if not args.check and not token:
        print("sem GITHUB_TOKEN: so confere (use --check ou defina o token)")
        return run("", check_only=True)
    return run(token, check_only=args.check)


# INDICE-MARCA dragonfly/program/garantir_nojekyll.py#P07-main
if __name__ == "__main__":
    sys.exit(main())
