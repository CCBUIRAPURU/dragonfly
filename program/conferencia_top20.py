# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 110 | dragonfly/program/conferencia_top20.py | TOP 20 | estado: usado, correcao lacunas 2026-12-27 10:57
# Resumo: conferencia independente do resolvedor
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/conferencia_top20.py#P01-conferir | parte conferir | linha 0022
#   entrada: dado do dono nomeado | saida: correcao ou lista de erros | quem chama: workflow testes-linha ou dono
#   erro que pega: caso ruim da lacuna, com prova, nunca silencio
#   teste: caso bom passa e caso ruim barra na rodada testes-linha
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/conferencia_top20.py#P02-main | parte main | linha 0026
#   entrada: dados da parte main | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
# Conferencia independente do TOP 20, fora do auditoria_top.py
# Uso: python3 40-conferencia-top20.py resolver-map.json
import json, sys
# INDICE-MARCA dragonfly/program/conferencia_top20.py#P01-conferir
def conferir(mapa):
    velhos=[k for k,v in mapa.items() if isinstance(v,str) and "fly/articles" in v]
    return {"total":len(mapa),"fly_articles":len(velhos),"ok":len(velhos)==0}
# INDICE-MARCA dragonfly/program/conferencia_top20.py#P02-main
if __name__=="__main__":
    if "--self-test" in sys.argv:
        assert conferir({"a":"https://andradepsa.github.io/dragonfly-game/articles/x/"})["ok"]
        assert not conferir({"a":"https://andradepsa.github.io/fly/articles/x/"})["ok"]
        print("self-test dois sentidos ok: bom passa, velho barra")
    else:
        print(conferir(json.load(open(sys.argv[1]))))
