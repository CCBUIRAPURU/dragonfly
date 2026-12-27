# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/test_queue_guard.py | teste TOP 7 e 10 | Auditor confere pelo TOP
# Resumo: teste do vigia de fila.
# Partes e funcoes, linha exata:
#   sem funcao no topo, script direto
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
# AUX 83 | dragonfly/program/test_queue_guard.py | teste TOP 7 e 10 | estado: teste
# Resumo: teste vigia de fila
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/test_queue_guard.py#P01-arquivo | parte arquivo | linha 0028
#   entrada: caso falso | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste TOP 7 e 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
# INDICE-MARCA dragonfly/program/test_queue_guard.py#P01-arquivo
import queue_guard as q
assert q.check_similar("Heat Islands in Cities",[("Heat islands in cities","x"),("Ocean tides","y")])["blocked"]
assert not q.check_similar("Quantum Gardens of Mars",[("Ocean tides","y")])["blocked"]
k,r=q.dedupe([{"slug":"a"},{"slug":"a"},{"slug":"b"}]); assert len(k)==2 and r["removed_duplicates"]==["a"] and len(r["confirmation"])==2
rep=q.rejected(lambda u: {"rejected":[{"slug":"z","reason":"titulo semelhante"}],"approved":[1,2]})
assert rep["game"]["rejected"]==1 and rep["game"]["approved"]==2
assert q.sync_check(["Dragonfly-abc"],{"abc":{"url":"https://x"}})["all_synced"]
assert not q.sync_check(["Dragonfly-nope"],{})["all_synced"]
k,r=q.cleanup([{"status":"released"},{"status":"published"},{"status":"queued"}])
assert len(k)==1 and r["released"]==1 and r["published"]==1
print("7/7 ok")
