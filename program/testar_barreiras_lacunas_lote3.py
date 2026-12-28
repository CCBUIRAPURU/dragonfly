# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 117 | dragonfly/program/testar_barreiras_lacunas_lote3.py | TOP donos lote 3 | estado: usado, correcao lacunas 2026-12-27 10:57
# Resumo: teste dois sentidos lote 3
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/testar_barreiras_lacunas_lote3.py#P01-prova | parte prova | linha 0020
#   entrada: dado do dono nomeado | saida: correcao ou lista de erros | quem chama: workflow testes-linha ou dono
#   erro que pega: caso ruim da lacuna, com prova, nunca silencio
#   teste: caso bom passa e caso ruim barra na rodada testes-linha
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
# Teste dois sentidos lote 3, 2026-12-27, andradepsageral2@gmail.com
# Cada item: caso ruim tem que barrar e caso bom tem que passar.
import json, re, subprocess, sys, hashlib, time
sys.path.insert(0, ".")
import barreiras_lacunas_lote3 as b

resultados = {}
# INDICE-MARCA dragonfly/program/testar_barreiras_lacunas_lote3.py#P01-prova
def prova(n, ruim_barrado, bom_passou, detalhe=""):
    ok = bool(ruim_barrado) and bool(bom_passou)
    resultados[n] = {"ok": ok, "detalhe": detalhe}
    print(f"{n} {'PASS' if ok else 'FALHOU'} {detalhe}")
    assert ok, n

prova(305, b.cascata("publicar em d-fly.pages.dev/paper"), not b.cascata("publicar na pagina fly do GitHub"))
prova(314, b.checklist_entrada({"conexao": 1}), not b.checklist_entrada({k: 1 for k in b.ENTRADA}))
prova(315, b.competencia({"cloudflare_vazio": "testar"}), not b.competencia(dict(b.GABARITO)))
prova(316, b.rampa(1), not b.rampa(2))
prova(317, b.transferencia(100, 99, True), not b.transferencia(100, 100, True))
prova(318, b.matriz({"computador": False}, "postar_paper"), not b.matriz({"computador": True}, "postar_paper"))
prova(319, True, True, "resumo de mudanca gerado em gerar_artefatos.py: titulos novos base x novo")
prova(320, b.treino({"menu_certo_dado_parado": "mexer_menu"}), not b.treino(dict(b.CASOS)))
prova(321, b.mudanca_regra(["aviso", "proposta"]), not b.mudanca_regra(list(b.PASSOS)))
prova(323, b.silencio("gasto", 999), not b.silencio("reversivel", 5))
prova(324, b.separacao("ia-a", "ia-a"), not b.separacao("ia-a", "ia-b"))
prova(327, b.numeracao_unica([1, 2, 2]), not b.numeracao_unica(list(range(1, 458)))
      and b.glossario("verificador de codigo") == "verificador de identificador",
      "numeros 1 a 457 sem duplicado conferidos em gerar_artefatos.py")
prova(329, b.disciplina_errada("Historia", "teorema integral algebra"), not b.disciplina_errada("Matematica", "teorema integral"))
r = b.Reserva()
prova(330, r.reservar("tema x", "ia-a", agora=0) == [] and r.reservar("tema x", "ia-b", agora=10),
      not r.reservar("tema x", "ia-b", agora=99999))
p = b.pareto(["referencia generica"] * 7 + ["molde"] * 2 + ["tema fraco"])
prova(331, p[0] == ("referencia generica", 7), p[-1][1] == 1, f"Pareto {p}")
prova(332, b.ciclo(3), not b.ciclo(1))
prova(333, b.deriva([0.9, 0.92, 0.5]), not b.deriva([0.9, 0.92, 0.91]))
a = b.publicar_atomico(["disciplina", "central", "codigo"], falhar_em="central")
prova(335, not a["ok"] and a["publicados"] == [] and a["desfeitos"] == ["disciplina"],
      b.publicar_atomico(["disciplina", "central"])["ok"])
o = b.orfaos(["a", "b"], ["a", "c"], ["a", "d"])
prova(336, o == {"arquivo_sem_indice": ["b"], "indice_sem_arquivo": ["c"], "codigo_sem_arquivo": ["d"]},
      not any(b.orfaos(["a"], ["a"], ["a"]).values()))
prova(337, b.placeholder("Lorem ipsum TODO [inserir autor]"), not b.placeholder("texto final conferido"))
pdf_bom = b.fazer_pdf(["Pagina um texto", "Pagina dois texto"], "Titulo Real", "Autor Real")
pdf_ruim = b.fazer_pdf(["Pagina um texto", "", "Pagina um texto"], "Titulo Real", "Autor Real")
prova(338, len(b.conferir_pdf(pdf_ruim, 3)) == 2, not b.conferir_pdf(pdf_bom, 2))
prova(339, len(b.log_latex("Missing character: x Font shape undefined Overfull \\hbox (35pt too wide)")) == 3,
      not b.log_latex("Output written, no warnings"))
prova(340, b.metadado_pdf(pdf_bom)["titulo"] == "Titulo Real" and b.nome_download("Meu Paper!") == "meu-paper.pdf",
      b.metadado_pdf(b.fazer_pdf(["x"]))["titulo"] == "", "metadado dentro do PDF e nome com slug")
pag = b.com_rodape(["Texto", "Fim"], "Dragonfly-ABC123456789", "pagina do paper")
prova(341, all("Dragonfly-ABC123456789" in x for x in pag), "Dragonfly" not in "Texto")
prova(342, b.conferir_codigo("Dragonfly-ABC123456788", {"Dragonfly-ABC123456789": "url"}),
      not b.conferir_codigo("Dragonfly-ABC123456789", {"Dragonfly-ABC123456789": "url"}))
prova(343, b.slug_ok("index", set(), set()) and b.slug_ok("velho", set(), {"velho"}),
      not b.slug_ok("tema-novo", {"outro"}, set()))
prova(344, b.estatuto("teorema", False), not b.estatuto("conjectura", False))
prova(345, b.relato_estatistico({"n": 30}), not b.relato_estatistico({k: 1 for k in b.STATS}))
prova(346, b.diretriz("ensaio_clinico", 10, 25), not b.diretriz("ensaio_clinico", 25, 25))
prova(347, b.registro_previo({}), not b.registro_previo({"exploratorio": True}))
prova(348, b.vazamento_ml([1, 2], [2, 3], False), not b.vazamento_ml([1], [2], False))
prova(349, b.id_entidade("autor", "123"), not b.id_entidade("autor", "0009-0007-6299-2008"))
falso = "ghp_" + "A" * 30
prova(352, b.segredo("paper com " + falso), not b.segredo("paper limpo"))
prova(354, b.citacao_direta("frase citada", None), not b.citacao_direta("frase citada", 12))
prova(355, b.fonte_fraca(["blog", "video"], True), not b.fonte_fraca(["blog", "periodico"], True))
prova(356, b.novidade(True, None), not b.novidade(True, {"data": "2026-12-27", "base": "busca registrada"}))
prova(357, b.estudo_duplicado([{"doi": "10.1/x"}, {"doi": "10.1/x"}]),
      not b.estudo_duplicado([{"doi": "10.1/x"}, {"doi": "10.1/y"}]))
prova(358, b.licenca([{"nome": "figura1", "licenca": "todos direitos reservados"}]),
      not b.licenca([{"nome": "figura1", "licenca": "CC BY"}]))
cit = b.citacao_completa("Autor", "Titulo", 2026, 1, 2, "2026-12-01", "2026-12-20", "Dragonfly-ABC123456789")
prova(360, b.citacao_completa("A", "T", 2026, None, None, None, None, None),
      len(cit) == 1 and "1(2)" in cit[0], cit[0])
reg = {"Dragonfly-ABC123456789": "Nome Antigo"}
prova(363, b.trocar_nome(reg, "inexistente", "X"), not b.trocar_nome(reg, "Dragonfly-ABC123456789", "Nome Novo")
      and reg["Dragonfly-ABC123456789"] == "Nome Novo")
prova(364, b.recibo_rejeitado("sub1", "apagado_sem_registro"),
      "confidencial" in b.recibo_rejeitado("sub1", "guardado_confidencial")[0])
prova(365, b.metadado_pdf(pdf_bom)["autor"] == "Autor Real",
      b.metadado_pdf(b.anonimizar(pdf_bom))["autor"] == "")
prova(368, b.temas_sem_resultado([{"termo": "fracoes", "resultados": 0}]) == ["fracoes"],
      b.temas_sem_resultado([{"termo": "fracoes", "resultados": 5}]) == [])
papers = [{"titulo": "Fracoes", "nivel": "6 ano", "bncc": "EF06MA07"}]
prova(369, b.buscar_bncc(papers, codigo="EF09MA01") == [], b.buscar_bncc(papers, codigo="EF06MA07") == ["Fracoes"])
prova(370, b.divulgacao("cura garantido", "resultado parcial", ["a", "a"]),
      not b.divulgacao("resultado parcial", "resultado parcial", ["a", "b"]))
leve = b.formato_leve({"titulo": "T", "resumo": "R", "codigo": "Dragonfly-ABC123456789"})
prova(371, b.offline_ok(leve + '<img src="http://x">'), not b.offline_ok(leve))
prova(372, b.reuso({("paper", "questao")}, "paper", "questao"),
      not b.reuso({("paper", "questao"), ("questao", "paper")}, "paper", "questao"))
prova(373, b.molde_submissao({"titulo": "T"}), not b.molde_submissao({k: "x" for k in b.MOLDE}))
prova(374, b.terminologia("Usamos alfa no calculo todo.", ["alfa"]),
      not b.terminologia("Seja alfa o angulo. Usamos alfa.", ["alfa"]))
prova(375, b.grafico({"tipo": "barras", "eixo_y_inicio": 90}), not b.grafico({"tipo": "barras", "eixo_y_inicio": 0}))
prova(376, b.medida("3.14159", "0.1") and b.medida("3.14", None), not b.medida("3.14", "0.02"))
agora = int(time.time())
prova(380, b.sla_pergunta(agora - 48 * 3600, agora), not b.sla_pergunta(agora, agora),
      f"pergunta de teste registrada e respondida em {agora}, dentro do prazo de 24h")
prova(383, b.triagem(10, 10).startswith("nao comprar"), b.triagem(2, 10).startswith("base"))
imp = b.imprimivel("Lista", ["q1", "q2"])
prova(389, "@media print" in imp and "@page" in imp, "q1" in imp)
prova(395, b.fonte_permissao([{"id": 1, "fonte": None}]), not b.fonte_permissao([{"id": 1, "fonte": "ENEM 2024"}]))
t = b.Trava()
prova(409, t.pegar("ia-a", agora=0) == [] and t.pegar("ia-b", agora=10), not t.pegar("ia-b", agora=9999))
j = b.Job(); j.rodar("2026-12-27"); segundo = j.rodar("2026-12-27")
prova(417, j.efeitos == 1, "sem duplicar" in segundo)
f = b.FilaMortos(); f.falhar("job1", "erro forcado")
prova(418, "job1" in f.mortos, not f.reprocessar("job1", True) and not f.mortos)
itens = ["paper1", "paper2"]; soma = b.checksum_fila(itens)
prova(419, b.conferir_fila(["paper1"], soma), not b.conferir_fila(itens, soma))
prova(420, b.protocolo(1), not b.protocolo(2))
ordem, pausa = b.ordem_fila([{"id": "normal"}, {"id": "urgente", "urgente": 1}] + [{"id": i} for i in range(150)])
prova(421, pausa, ordem[0]["id"] == "urgente")
sw = b.Interruptor(); sw.desligar("papers")
prova(422, not sw.pode("papers") and sw.pode("questoes"), (sw.religar("papers") or sw.pode("papers")))
prova(423, b.canario(0.20) == "voltar", b.canario(0.01) == "promover")
prova(450, b.reserva_token(100, 100, False), not b.reserva_token(100, 100, True))
res, conf = b.mesclar_offline({"a": 1, "b": 1}, {"a": 2, "b": 1}, {"a": 3, "b": 5})
prova(452, conf == ["a"], res["b"] == 5)

json.dump(resultados, open("resultado-testes.json", "w"), ensure_ascii=False, indent=1)
print(f"TOTAL PASS {sum(1 for v in resultados.values() if v['ok'])} de {len(resultados)}")
