# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/test_github_direct.py | teste PORTO SEGURO | Auditor confere pelo TOP
# Resumo: teste do envio com login, nao mexer no original.
# Partes e funcoes, linha exata:
#   Resp linha 0066
#   fake_open linha 0074
#   fake_open2 linha 0085
# Entrada: envio de teste.
# Saida: passou ou falhou.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 82 | dragonfly/program/test_github_direct.py | teste PORTO SEGURO | estado: teste
# Resumo: teste envio com login
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/test_github_direct.py#P01-resp | parte Resp | linha 0090
#   entrada: caso falso | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste PORTO SEGURO, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/test_github_direct.py#P02-fake-open | parte fake_open | linha 0099
#   entrada: caso falso | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste PORTO SEGURO, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/test_github_direct.py#P03-fake-open2 | parte fake_open2 | linha 0111
#   entrada: caso falso | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste PORTO SEGURO, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
import io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from github_direct import (resolve, register, submit, validate_article,
                           get_token, redact, auth_check, token_write_article)

maps = {"SzPM65PEGhQE": {"code": "SzPM65PEGhQE",
                         "url": "https://exemplo.org/paper", "title": "Paper"}}
assert resolve("Dragonfly-SzPM65PEGhQE", maps)["found"]
assert not resolve("Dragonfly-AAAAAAAAAAAA", maps)["found"]
r = register("https://exemplo.org/paper", maps)
assert r["existing"] and r["code"].endswith("SzPM65PEGhQE")
r = register("https://exemplo.org/novo", maps)
assert not r["existing"] and r["dry_run"] and len(r["code"]) == 22
wrote = []
r = register("https://exemplo.org/novo2", maps, write=True,
             writer=lambda c, u: wrote.append((c, u)))
assert r["written"] and wrote
try:
    register("http://exemplo.org/x", maps); assert False
except ValueError:
    pass
art = {"discipline": "Game", "slug": "teste-direto-github",
       "title": "Teste", "sections": [{}] * 5}
s = submit(art)
assert s["dry_run"] and "dragonfly-game/article-inbox" in s["destination"]
wrote2 = []
s = submit(art, write=True, writer=lambda a, d: wrote2.append(d))
assert s["written"] and wrote2
try:
    submit({"discipline": "X", "slug": "a", "title": "t", "sections": []})
    assert False
except ValueError:
    pass

# Token escondido: origem cofre, valor nunca sai em texto
fake = "ghp_" + "A" * 36
tok, origem = get_token(env={"DRAGONFLY_GITHUB_TOKEN": fake})
assert tok == fake and "cofre" in origem
assert fake not in redact("erro com " + fake, fake)
assert fake not in redact("erro " + fake)
tok2, _ = get_token(env={}, runner=lambda: type("R", (), {
    "returncode": 0, "stdout": fake + "\n"})())
assert tok2 == fake
tok3, _ = get_token(env={}, runner=lambda: type("R", (), {
    "returncode": 1, "stdout": ""})())
assert tok3 is None

# auth-check com API falsa: mostra login, nunca token
# INDICE-MARCA dragonfly/program/test_github_direct.py#P01-resp
class Resp:
    status = 200
    def __init__(self, data): self.data = data
    def read(self): return json.dumps(self.data).encode()
    def __enter__(self): return self
    def __exit__(self, *a): return False

seen = {}
# INDICE-MARCA dragonfly/program/test_github_direct.py#P02-fake-open
def fake_open(req, timeout=0):
    seen["auth"] = req.headers.get("Authorization", "")
    return Resp({"login": "andradepsa"})
out = auth_check(token=fake, origin="teste", opener=fake_open)
assert out["login"] == "andradepsa" and out["token_mostrado"] is False
assert seen["auth"] == "Bearer " + fake
assert fake not in json.dumps(out)

# Envio com token: GET 404 depois PUT, sem gh, sem login
import urllib.error
calls = []
# INDICE-MARCA dragonfly/program/test_github_direct.py#P03-fake-open2
def fake_open2(req, timeout=0):
    calls.append(req.method)
    if req.method == "GET":
        raise urllib.error.HTTPError(req.full_url, 404, "nf", {},
                                     io.BytesIO(b'{"message":"Not Found"}'))
    return Resp({"content": {"sha": "abc"}, "commit": {"sha": "def"}})
res = token_write_article(art, validate_article(art), token=fake,
                          opener=fake_open2)
assert calls == ["GET", "GET", "PUT"] and res["commit"] == "def"
print("TESTES LOCAIS: 15/15 OK")
