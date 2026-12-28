# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 113 | dragonfly/program/estado_codigo.py | TOP 3 e 4 | estado: usado, correcao lacunas 2026-12-27 10:57
# Resumo: codigo novo pendente na janela do build
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/estado_codigo.py#P01-estado-codigo | parte estado_codigo | linha 0021
#   entrada: dado do dono nomeado | saida: correcao ou lista de erros | quem chama: workflow testes-linha ou dono
#   erro que pega: caso ruim da lacuna, com prova, nunca silencio
#   teste: caso bom passa e caso ruim barra na rodada testes-linha
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/estado_codigo.py#P02-main | parte main | linha 0030
#   entrada: dados da parte main | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
# Patch verificador: codigo novo 404 na janela do build e pendente, nao erro real
JANELA_MIN=10
# INDICE-MARCA dragonfly/program/estado_codigo.py#P01-estado-codigo
def estado_codigo(http_status, idade_min):
    if http_status==200:
        return "ok"
    if http_status==404 and idade_min<JANELA_MIN:
        return "pendente-build"
    if http_status==404:
        return "erro-real"
    return "conferir"
# INDICE-MARCA dragonfly/program/estado_codigo.py#P02-main
if __name__=="__main__":
    assert estado_codigo(200,0)=="ok"
    assert estado_codigo(404,3)=="pendente-build"
    assert estado_codigo(404,10)=="erro-real"
    assert estado_codigo(404,60)=="erro-real"
    print("self-test ok: novo pendente, velho erro real, 200 ok")
