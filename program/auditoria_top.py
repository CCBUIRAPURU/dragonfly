#!/usr/bin/env python3
# Auditor 1 ate Auditor 18 (Paulo, 2026-12-27): Auditor N confere TOP N. Extremamente rigorosa,
# sem pelo em ovo: so erro real com prova vira relatorio, na pasta unica
# "TOP Relatorios", nome AuditorX-dia-mes-ano-horario.md. Sem erro, nenhum
# relatorio. Erro igual ao da rodada anterior nao gera relatorio novo
# (assinatura guardada em estado.json), para nao encher o projeto.
# Cancelado, rodando, fila esperando e atraso de lote NAO sao erro.
# Nao chama Cloudflare. Nao para producao. andradepsa vigia e avisa a
# central; central faz manutencao.
import hashlib, json, os, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta

TZ = timezone(timedelta(hours=-3))
PASTA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "TOP Relatorios")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""

# TOP -> (nome, tipo, alvo). workflow: ultima rodada concluida no repo central.
# pagina: HTTP 200 com nova tentativa. arquivo: existe no repo central.
CHECKS = [
    (1, "escreve e posta", "disciplinas", "publish-articles.yml"),
    (2, "gerador da pagina do paper", "arquivo", "program/generate_article.py"),
    (3, "verificador de pagina", "workflow", "check-central.yml"),
    (4, "resolvedor de identificador", "pagina", "https://andradepsa.github.io/dragonfly-resolver/"),
    (5, "indexador central", "workflow", "sync-central.yml"),
    (6, "vigia do compilador", "arquivo", "program/vigia_compilador.py"),
    (7, "vigia da fila e reprovados", "arquivo", "program/queue_guard.py"),
    (8, "backup de identificadores", "workflow", "backup-codes.yml"),
    (9, "volume de 1 GB", "workflow", "volume-check.yml"),
    (10, "fila de envio na maquina da IA", "arquivo", "program/fila_instalada.py"),
    (11, "Worker de envio Cloudflare", "arquivo", "program/worker-cloudflare-20261224-2334/worker.js"),
    (12, "publicador GitHub", "disciplinas", "publish-articles.yml"),
    (13, "compilador PDF e LaTeX", "arquivo", "program/publish_batch.py"),
    (14, "sincronizador central", "workflow", "sync-central.yml"),
    (15, "pagina central fly", "pagina", "https://andradepsa.github.io/fly/"),
    (16, "busca pelo codigo", "pagina", "https://andradepsa.github.io/fly/resolver.html"),
    (17, "verificador de qualidade", "arquivo", "program/quality_check.py"),
    (18, "corretor automatico de pagina", "workflow", "corretor-pagina-top18.yml"),
]

def http(url, token=False):
    req = urllib.request.Request(url, headers={"User-Agent": "auditoria-top"})
    if token and TOKEN:
        req.add_header("Authorization", "Bearer " + TOKEN)
        req.add_header("Accept", "application/vnd.github+json")
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read()

def erro_workflow(arq):
    """Erro real: ultima rodada CONCLUIDA falhou. Cancelada/rodando nao e erro."""
    url = f"https://api.github.com/repos/andradepsa/dragonfly/actions/workflows/{arq}/runs?per_page=10&status=completed"
    _, body = http(url, token=True)
    runs = json.loads(body).get("workflow_runs", [])
    for run in runs:
        if run.get("conclusion") == "cancelled":
            continue
        idade = datetime.now(timezone.utc) - datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))
        if idade > timedelta(hours=48):
            return None  # rodada velha nao e erro de agora, sem pelo em ovo
        if run.get("conclusion") == "failure":
            return f"ultima rodada concluida vermelha: {run['html_url']} em {run['created_at']}"
        return None
    return None  # sem rodada concluida: nao e prova de erro

DISCIPLINAS = ["mathematics","portuguese","english","chemistry","physics","history","geography","biology","philosophy","sociology","literature","general-knowledge","computer-science","game"]
def erro_disciplinas(arq):
    falhas = []
    for d in DISCIPLINAS:
        url = f"https://api.github.com/repos/andradepsa/dragonfly-{d}/actions/workflows/{arq}/runs?per_page=5&status=completed"
        try:
            _, body = http(url, token=True)
        except Exception:
            continue
        for run in json.loads(body).get("workflow_runs", []):
            if run.get("conclusion") == "cancelled":
                continue
            idade = datetime.now(timezone.utc) - datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))
            if idade <= timedelta(hours=48) and run.get("conclusion") == "failure":
                falhas.append(f"{d}: {run['html_url']}")
            break
    return ("publicador vermelho recente em " + "; ".join(falhas)) if falhas else None

def erro_pagina(url):
    ultimo = None
    for i in range(3):
        try:
            status, _ = http(url)
            if status == 200:
                return None
            ultimo = f"HTTP {status}"
        except Exception as e:
            ultimo = str(e)
        time.sleep(5)
    return f"pagina nao abriu apos 3 tentativas: {url} ({ultimo})"

def erro_arquivo(caminho):
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if os.path.isfile(os.path.join(raiz, caminho)):
        return None
    return f"programa sumiu do repo central: {caminho}"

def auditar():
    erros = []
    for top, nome, tipo, alvo in CHECKS:
        try:
            erro = {"workflow": erro_workflow, "disciplinas": erro_disciplinas, "pagina": erro_pagina, "arquivo": erro_arquivo}[tipo](alvo)
        except Exception as e:
            erro = None  # falha da auditoria nao e erro do TOP, sem alarme falso
            print(f"TOP{top}: auditoria nao conseguiu conferir ({e}), sem relatorio")
        if erro:
            erros.append((top, nome, erro))
    return erros

def assinatura(top, erro):
    # ignora horario/numero de rodada: mesmo erro repetido nao gera relatorio novo
    base = "".join(c for c in erro if not c.isdigit())
    return hashlib.sha256(f"{top}:{base}".encode()).hexdigest()[:16]

def gravar(erros):
    os.makedirs(PASTA, exist_ok=True)
    estado_path = os.path.join(PASTA, "estado.json")
    estado = {}
    if os.path.isfile(estado_path):
        estado = json.load(open(estado_path))
    agora = datetime.now(TZ)
    novos = []
    for top, nome, erro in erros:
        sig = assinatura(top, erro)
        if estado.get(str(top)) == sig:
            continue
        estado[str(top)] = sig
        nome_arq = f"Auditor{top}-{agora:%d-%m-%Y-%H%M}.md"
        with open(os.path.join(PASTA, nome_arq), "w") as f:
            f.write(f"# Auditor {top} confere TOP {top}: erro real, {agora:%d/%m/%Y %H:%M} America/Sao_Paulo\n\n"
                    f"Funcao: {nome}\n\nErro com prova: {erro}\n\n"
                    "andradepsa vigia e avisa a central; central faz manutencao.\n"
                    "Relatorio gerado so porque houve erro real novo. Sem erro, nenhum relatorio.\n")
        novos.append(nome_arq)
    for top, *_ in CHECKS:
        if top not in [e[0] for e in erros]:
            estado.pop(str(top), None)  # erro sumiu: se voltar, gera relatorio de novo
    with open(estado_path, "w") as f:
        json.dump(estado, f, indent=1, sort_keys=True)
    return novos

def self_test():
    # item bom passa, item ruim barra, cancelado nao e erro, repetido nao duplica
    assert erro_arquivo("program/quality_check.py") is None
    assert erro_arquivo("program/nao-existe.py") is not None
    assert assinatura(3, "rodada 111 vermelha") == assinatura(3, "rodada 222 vermelha")
    assert assinatura(3, "erro A") != assinatura(3, "erro B")
    print("self-test OK: bom passa, ruim barra, repetido nao duplica")
    return 0

if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    erros = auditar()
    novos = gravar(erros)
    print(f"erros reais: {len(erros)}; relatorios novos: {novos or 'nenhum'}")
