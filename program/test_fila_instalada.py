#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/test_fila_instalada.py | teste TOP 10 | Auditor confere pelo TOP
# Resumo: teste da fila instalada.
# Partes e funcoes, linha exata:
#   paper linha 0047
#   Resp linha 0063
# Entrada: fila de teste.
# Saida: passou ou falhou.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 81 | dragonfly/program/test_fila_instalada.py | teste TOP 10 | estado: teste
# Resumo: teste da fila instalada
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/test_fila_instalada.py#P01-paper | parte paper | linha 0047
#   entrada: caso falso | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/test_fila_instalada.py#P02-resp | parte Resp | linha 0063
#   entrada: caso falso | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/test_fila_instalada.py#P03-horario-quebrado | parte horario quebrado do postador | linha 0123
#   entrada: identidades das IAs e relogio simulado | saida: offsets espalhados e espacamento de 300 segundos
#   quem chama: manual | erro que pega: postador de todas as IAs no minuto redondo ou ritmo alterado
#   teste: este arquivo, bom passa ruim barra | dependencia: nenhum relay, nenhuma chamada externa
#   volta atras: versao anterior no Git
# INDICE-MARCAS-FIM
"""Teste/auditoria da fila instalada, fora de producao (2026-12-24)."""
import gzip, http.client, io, json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import fila_instalada as F

# INDICE-MARCA dragonfly/program/test_fila_instalada.py#P01-paper
def paper(i, disc):
    txt = " ".join(["research evidence method result analysis"] * 220)
    return {"slug": f"teste-fila-valido-{i:05d}", "discipline": disc,
      "title": "A Valid Test Paper About Research Methods And Evidence",
      "article_type": "review", "language": "en",
      "author": F.AUTHOR, "orcid": F.ORCID,
      "published_at": "2026-12-24T21:49:00Z",
      "abstract": " ".join(["objective method result conclusion evidence"] * 32),
      "keywords": ["research", "evidence", "method"],
      "sections": [{"title": t, "text": txt} for t in F.SECTION_TITLES],
      "declarations": {k: "none" for k in ("ethics","funding","conflict_of_interest",
        "data_availability","author_contributions","license")},
      "references": [{"authors":"A, B.","year":2024,"title":"Real Title",
        "source":"Journal","doi":"10.1000/test"}] * 5}

# INDICE-MARCA dragonfly/program/test_fila_instalada.py#P02-resp
class Resp(io.BytesIO):
    status = 200
    def __enter__(self): return self
    def __exit__(self, *a): pass

with tempfile.TemporaryDirectory() as td:
    home = f"{td}/dados"
    items = [paper(i, F.DISCIPLINES[i % 14]) for i in range(140)]
    assert not F.validate_article(items[0])
    # Method vale como Approach (padrao real research/case-study/game-design),
    # sem renomear o paper guardado. Correcao 2026-12-24.
    mp = paper(999, "game"); mp["article_type"] = "game-design"
    mp["sections"][2]["title"] = "Method"
    assert not F.validate_article(mp), F.validate_article(mp)
    rp = paper(998, "mathematics"); rp["article_type"] = "research"
    rp["sections"][2]["title"] = "Method"
    rp["sections"][3]["title"] = "Results and Discussion"
    assert not F.validate_article(rp), F.validate_article(rp)
    rel = F.to_relay_format(mp)
    assert [x["title"] for x in rel["sections"]] == [x["title"] for x in mp["sections"]]
    bad_t = paper(997, "english"); bad_t["sections"][2]["title"] = "Whatever"
    assert F.validate_article(bad_t)
    r = F.enqueue(home, items); assert r["added"] == 140 and not r["invalid"], r
    r = F.enqueue(home, items[:10]); assert r["duplicates"] == 10, r
    bad = dict(items[0]); bad["slug"] = "teste-invalido-0001"; bad["abstract"] = "curto"
    r = F.enqueue(home, [bad]); assert r["added"] == 0 and r["invalid"], r
    r = F.send_window(home, write=False, now=1000.0)
    assert r["would_release"] == 40 and r["relay_calls"] == 0, r
    calls = []
    def opener(req, timeout=0):
        raw = gzip.decompress(req.data) if req.headers.get("Content-encoding") == "gzip" else req.data
        calls.append(json.loads(raw))
        arts = calls[-1]["articles"]
        assert arts[0]["author"]["name"] == F.AUTHOR
        assert arts[0]["sections"][3]["title"] == "Development and Discussion"
        assert "body" in arts[0]["sections"][0]
        return Resp(json.dumps({"ok": True, "delivered":
            [{"slug": a["slug"]} for a in arts], "failed": []}).encode())
    r = F.send_window(home, write=True, opener=opener, now=1000.0)
    assert r["released"] == 40 and sum(len(c["articles"]) for c in calls) == 40 and all(len(c["articles"]) <= 4 for c in calls), r
    assert F.status(home)["sent"] == 40
    r = F.send_window(home, write=True, opener=opener, now=1060.0)
    assert r["released"] == 0 and r["wait_seconds"] == 240.0, r
    assert F.MAX_WAITING_INSTALLED == 1000000 and F.LIMIT_PER_WINDOW == 40
    # IncompleteRead na resposta: tenta de novo o mesmo lote e entrega.
    tries = []
    def flaky(req, timeout=0):
        tries.append(1)
        if len(tries) == 1:
            raise http.client.IncompleteRead(b"parcial")
        raw = gzip.decompress(req.data) if req.headers.get("Content-encoding") == "gzip" else req.data
        arts = json.loads(raw)["articles"]
        return Resp(json.dumps({"ok": True, "delivered":
            [{"slug": a["slug"]} for a in arts], "failed": []}).encode())
    code, out = F.relay_post(home, items[:2], opener=flaky, sleep=lambda x: None)
    assert code == 200 and len(tries) == 2 and len(out["delivered"]) == 2, (code, out)
assert F.disciplina_prioritaria({"game": 100, "biology": 2000}, {"game": 0, "biology": 5}) == "game"
assert F.disciplina_prioritaria({"game": 100, "biology": 2000}, {"game": 3, "biology": 0}) == "biology"
assert F.disciplina_prioritaria({"game": 100, "biology": 2000}, {"game": 3, "biology": 5}) == "game"
# INDICE-MARCA dragonfly/program/test_fila_instalada.py#P03-horario-quebrado
contas = ["andradepsa@gmail.com", "andradepsageral@gmail.com",
          "andradepsageral2@gmail.com", "andradepsageral3@gmail.com",
          "10matematico10@gmail.com", "a78247431@gmail.com",
          "revistazen10@gmail.com", "ccbuirapuru@gmail.com"]
offsets = [F.horario_quebrado_postador(c) for c in contas]
assert len(set(offsets)) == len(contas), offsets
assert all(0 < o < 300 for o in offsets), offsets
for c in contas:
    t0 = F.proximo_horario_quebrado(1000.0, c)
    t1 = F.proximo_horario_quebrado(t0 + 1, c)
    assert 1000.0 < t0 <= 1300.0 and t1 - t0 == 300, (c, t0, t1)
with tempfile.TemporaryDirectory() as td:
    home = f"{td}/dados"; ident = F.submitter_id(home)
    t0 = F.proximo_horario_quebrado(1000.0, ident)
    relogio_simulado = iter([1000.0, 1000.0, t0, t0, t0 + 300, t0 + 300])
    esperas = []
    out = F.daemon(home, max_runs=3, sleep=esperas.append,
                   log=lambda *a, **k: None,
                   now_fn=lambda: next(relogio_simulado))
    assert out["daemon_runs"] == 3, out
    assert esperas == [t0 - 1000.0, 300, 300], esperas
print("OK horario quebrado: offsets", offsets, "espacamento 300s, ritmo 40/5min")
print("OK fila: valido entra, invalido barrado local, seco 40, lote 1 chamada formato relay, trava 240s, teto 20000")
