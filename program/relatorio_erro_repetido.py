# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 111 | dragonfly/program/relatorio_erro_repetido.py | TOP 20 e Auditor 20 | estado: usado, correcao lacunas 2026-12-27 10:57
# Resumo: erro repetido com idade prazo e escalacao
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/relatorio_erro_repetido.py#P01-anotar-repetidos | parte anotar_repetidos | linha 0024
#   entrada: dado do dono nomeado | saida: correcao ou lista de erros | quem chama: workflow testes-linha ou dono
#   erro que pega: caso ruim da lacuna, com prova, nunca silencio
#   teste: caso bom passa e caso ruim barra na rodada testes-linha
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/relatorio_erro_repetido.py#P02-main | parte main | linha 0041
#   entrada: dados da parte main | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
# Patch para auditoria_top.py: erro real repetido ganha idade, prazo e escalacao
# Inserir a funcao e chamar no gravar() com o estado anterior de erros.
import relogio  # relogio unico pasta central, nenhum relogio proprio
from datetime import datetime, timezone
PRAZO_HORAS=48
# INDICE-MARCA dragonfly/program/relatorio_erro_repetido.py#P01-anotar-repetidos
def anotar_repetidos(erros, estado, agora=None):
    """erros: lista (top, regra, prova). estado: dict chave -> primeira vez ISO.
    Devolve linhas de relatorio; erro repetido nao some, volta com idade."""
    agora=agora or relogio.agora_dt()
    linhas=[]
    for top, regra, prova in erros:
        chave=f"{top}/{regra}"
        primeira=estado.get(chave)
        if primeira is None:
            estado[chave]=agora.isoformat()
            linhas.append(f"ERRO NOVO Auditor{top}/{regra}: {prova} prazo {PRAZO_HORAS}h")
        else:
            idade=(agora-datetime.fromisoformat(primeira)).total_seconds()/3600
            nivel="ESCALADO para central e andradepsa" if idade>=PRAZO_HORAS else "em prazo"
            linhas.append(f"ERRO REPETIDO Auditor{top}/{regra}: idade {idade:.0f}h, {nivel}: {prova}")
    return linhas
# INDICE-MARCA dragonfly/program/relatorio_erro_repetido.py#P02-main
if __name__=="__main__":
    from datetime import timedelta
    t0=datetime(2026,12,27,tzinfo=timezone.utc); estado={}
    assert "ERRO NOVO" in anotar_repetidos([(3,"link","404 x")],estado,t0)[0]
    assert "idade 10h" in anotar_repetidos([(3,"link","404 x")],estado,t0+timedelta(hours=10))[0]
    assert "ESCALADO" in anotar_repetidos([(3,"link","404 x")],estado,t0+timedelta(hours=49))[0]
    print("self-test ok: novo, repetido com idade, vencido escalado")
