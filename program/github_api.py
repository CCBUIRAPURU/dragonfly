#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/github_api.py | base TOP 12 | Auditor confere pelo TOP
# Resumo: chamadas a API do GitHub com cuidado de limite.
# Partes e funcoes, linha exata:
#   repo_for linha 0062
#   token_from_env linha 0073
#   api linha 0076
#   no_token linha 0090
#   submit linha 0099
#   dispatch linha 0131
#   status linha 0144
#   main linha 0155
# Entrada: pedidos dos programas.
# Saida: resposta da API.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 62 | dragonfly/program/github_api.py | base TOP 12 | estado: usado
# Resumo: chamadas API GitHub com cuidado de limite
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/github_api.py#P01-repo-for | parte repo_for | linha 0122
#   entrada: repo e arquivo | saida: resposta API | quem chama: publish_batch, audit, tests
#   erro que pega: divergencia desta parte contra o esperado do base TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/github_api.py#P02-token-from-env | parte token_from_env | linha 0134
#   entrada: repo e arquivo | saida: resposta API | quem chama: publish_batch, audit, tests
#   erro que pega: divergencia desta parte contra o esperado do base TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/github_api.py#P03-api | parte api | linha 0138
#   entrada: repo e arquivo | saida: resposta API | quem chama: publish_batch, audit, tests
#   erro que pega: divergencia desta parte contra o esperado do base TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/github_api.py#P04-no-token | parte no_token | linha 0153
#   entrada: repo e arquivo | saida: resposta API | quem chama: publish_batch, audit, tests
#   erro que pega: divergencia desta parte contra o esperado do base TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/github_api.py#P05-submit | parte submit | linha 0163
#   entrada: repo e arquivo | saida: resposta API | quem chama: publish_batch, audit, tests
#   erro que pega: divergencia desta parte contra o esperado do base TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/github_api.py#P06-dispatch | parte dispatch | linha 0196
#   entrada: repo e arquivo | saida: resposta API | quem chama: publish_batch, audit, tests
#   erro que pega: divergencia desta parte contra o esperado do base TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/github_api.py#P07-status | parte status | linha 0210
#   entrada: repo e arquivo | saida: resposta API | quem chama: publish_batch, audit, tests
#   erro que pega: divergencia desta parte contra o esperado do base TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/github_api.py#P08-main | parte main | linha 0222
#   entrada: repo e arquivo | saida: resposta API | quem chama: publish_batch, audit, tests
#   erro que pega: divergencia desta parte contra o esperado do base TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/github_api.py#P09-main | parte main | linha 0237
#   entrada: repo e arquivo | saida: resposta API | quem chama: publish_batch, audit, tests
#   erro que pega: divergencia desta parte contra o esperado do base TOP 12, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Dragonfly GitHub API integration — no key is ever stored or exposed.

How the integrated system works (no personal token in the repo/page/chat):

1. Inside GitHub Actions, GitHub itself injects the short-lived automatic
   token as ``secrets.GITHUB_TOKEN``. The workflow
   ``.github/workflows/publish-articles.yml`` declares only
   ``permissions: contents: write`` and uses that automatic token to commit
   the published article back to the same repository. Nobody creates, copies
   or sees a key; the token expires with the job.
2. To submit an article, an AI only needs ONE already-authorized write route
   to drop the JSON into ``article-inbox/`` of the discipline repository
   (GitHub connector/app, a browser already logged in as andradepsa, or this
   program run in an environment where a token is already provided through
   the environment / CI secret / secure vault). That single inbox commit
   triggers Actions, which runs pre-test -> rigorous quality -> publishing
   test -> LaTeX/PDF/page -> commit, all by itself.
3. This program reads a token ONLY from the environment variables
   GITHUB_TOKEN / GH_TOKEN (e.g. injected by CI or a secure vault). It never
   accepts a token as a command-line argument, never prints it, never writes
   it to a file, and refuses to submit content that looks like a secret.

Usage:
  python3 program/github_api.py submit article.json [--dry-run]
  python3 program/github_api.py dispatch Mathematics [--dry-run]
  python3 program/github_api.py status Mathematics
  python3 program/github_api.py route Mathematics
Exit codes: 0 ok, 1 validation/API error, 2 no authorized token in env.
"""
import argparse, base64, json, os, pathlib, re, sys, urllib.request, urllib.error
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import CFG, slugify

OWNER = "andradepsa"
API = "https://api.github.com"
SECRET_PATTERNS = [r"gh[pousr]_[A-Za-z0-9]{20,}", r"github_pat_[A-Za-z0-9_]{20,}",
                   r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"sk-[A-Za-z0-9]{20,}"]

# INDICE-MARCA dragonfly/program/github_api.py#P01-repo-for
def repo_for(discipline):
    for p in CFG.get("projects", []):
        if p.get("discipline") == discipline:
            return p["repository"]
    slug = slugify(discipline)
    if discipline in CFG.get("disciplines", []):
        return f"dragonfly-{slug}"
    if CFG.get("discipline") == discipline:  # running inside a discipline repo
        return f"dragonfly-{slug}"
    raise SystemExit(f"unknown discipline: {discipline!r} (expected one of {CFG.get('disciplines')})")

# INDICE-MARCA dragonfly/program/github_api.py#P02-token-from-env
def token_from_env():
    return os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""

# INDICE-MARCA dragonfly/program/github_api.py#P03-api
def api(method, path, token, payload=None):
    req = urllib.request.Request(API + path, method=method,
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "dragonfly-publisher",
                 "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read().decode()
            return r.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")[:500]
        return e.code, {"message": body}

# INDICE-MARCA dragonfly/program/github_api.py#P04-no-token
def no_token():
    print("No authorized GitHub token in this environment (GITHUB_TOKEN/GH_TOKEN unset).\n"
          "Nothing was sent and no key was requested. Use an already-authorized route:\n"
          "the GitHub connector/app, a browser already logged in as andradepsa, or a\n"
          "CI/secure-vault environment that injects the token. Never paste a token,\n"
          "password or code into chat, the site or the repository. Inside GitHub\n"
          "Actions no key is needed at all: secrets.GITHUB_TOKEN is automatic.")
    return 2

# INDICE-MARCA dragonfly/program/github_api.py#P05-submit
def submit(path, dry_run=False):
    raw = pathlib.Path(path).read_bytes()
    text = raw.decode("utf-8")
    for pat in SECRET_PATTERNS:
        if re.search(pat, text):
            print("REFUSED: article content matches a secret pattern; nothing sent."); return 1
    a = json.loads(text)
    from pre_test_article import validate
    errors = validate(a)
    if errors:
        print("Pre-test rejected; nothing sent:"); [print(" -", e) for e in errors]; return 1
    repo = repo_for(a["discipline"])
    dest = f"article-inbox/{a['slug']}.json"
    print(f"route: {OWNER}/{repo} -> {dest} ({len(raw)} bytes, discipline {a['discipline']})")
    if dry_run:
        print("dry-run: validated and routed; no API call, no token read."); return 0
    token = token_from_env()
    if not token: return no_token()
    status, cur = api("GET", f"/repos/{OWNER}/{repo}/contents/{dest}?ref=main", token)
    payload = {"message": f"Dragonfly inbox: {a['slug']}", "branch": "main",
               "content": base64.b64encode(raw).decode()}
    if status == 200 and cur.get("sha"):
        if base64.b64decode(cur.get("content", "")).decode(errors="replace") == text:
            print("already in inbox, identical; nothing to do."); return 0
        payload["sha"] = cur["sha"]
    status, resp = api("PUT", f"/repos/{OWNER}/{repo}/contents/{dest}", token, payload)
    if status not in (200, 201):
        print(f"GitHub API error {status}: {str(resp.get('message',''))[:300]}"); return 1
    print(f"submitted: https://github.com/{OWNER}/{repo}/blob/main/{dest}")
    print("Actions publish-articles.yml now runs by itself (automatic GITHUB_TOKEN).")
    return 0

# INDICE-MARCA dragonfly/program/github_api.py#P06-dispatch
def dispatch(discipline, dry_run=False):
    repo = repo_for(discipline)
    print(f"route: POST /repos/{OWNER}/{repo}/actions/workflows/publish-articles.yml/dispatches (ref=main)")
    if dry_run:
        print("dry-run: no API call, no token read."); return 0
    token = token_from_env()
    if not token: return no_token()
    status, resp = api("POST", f"/repos/{OWNER}/{repo}/actions/workflows/publish-articles.yml/dispatches",
                       token, {"ref": "main"})
    if status != 204:
        print(f"GitHub API error {status}: {str(resp.get('message',''))[:300]}"); return 1
    print("workflow dispatched."); return 0

# INDICE-MARCA dragonfly/program/github_api.py#P07-status
def status(discipline):
    repo = repo_for(discipline)
    token = token_from_env()
    if not token: return no_token()
    code, resp = api("GET", f"/repos/{OWNER}/{repo}/actions/workflows/publish-articles.yml/runs?per_page=5", token)
    if code != 200:
        print(f"GitHub API error {code}: {str(resp.get('message',''))[:300]}"); return 1
    for run in resp.get("workflow_runs", []):
        print(run.get("created_at"), run.get("status"), run.get("conclusion"), run.get("html_url"))
    return 0

# INDICE-MARCA dragonfly/program/github_api.py#P08-main
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("submit"); s.add_argument("file"); s.add_argument("--dry-run", action="store_true")
    d = sub.add_parser("dispatch"); d.add_argument("discipline"); d.add_argument("--dry-run", action="store_true")
    t = sub.add_parser("status"); t.add_argument("discipline")
    r = sub.add_parser("route"); r.add_argument("discipline")
    args = ap.parse_args()
    if args.cmd == "submit": return submit(args.file, args.dry_run)
    if args.cmd == "dispatch": return dispatch(args.discipline, args.dry_run)
    if args.cmd == "status": return status(args.discipline)
    print(f"{OWNER}/{repo_for(args.discipline)}  inbox: article-inbox/  workflow: publish-articles.yml")
    return 0

# INDICE-MARCA dragonfly/program/github_api.py#P09-main
if __name__ == "__main__":
    sys.exit(main())
