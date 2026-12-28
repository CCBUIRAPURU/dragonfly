# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 112 | dragonfly/program/alerta_inbox.py | TOP 24 | estado: usado, correcao lacunas 2026-12-27 10:57
# Resumo: alerta inbox parada e fila velha
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/alerta_inbox.py#P01-alertas | parte alertas | linha 0024
#   entrada: dado do dono nomeado | saida: correcao ou lista de erros | quem chama: workflow testes-linha ou dono
#   erro que pega: caso ruim da lacuna, com prova, nunca silencio
#   teste: caso bom passa e caso ruim barra na rodada testes-linha
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/alerta_inbox.py#P02-main | parte main | linha 0041
#   entrada: execucao direta | saida: self-test bom cala e ruim alerta | quem chama: manual e testes-linha
#   erro que pega: alerta quebrado, com prova, nunca silencio
#   teste: caso bom passa e caso ruim barra na rodada testes-linha
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
# Patch TOP 24: alerta de inbox parada e fila.json velho
# Entrada: fila.json da fly. Saida: lista de alertas, vazia se saudavel.
import relogio  # relogio unico pasta central, nenhum relogio proprio
from datetime import datetime, timezone
IDADE_MAX_HORAS=2
# INDICE-MARCA dragonfly/program/alerta_inbox.py#P01-alertas
def alertas(fila, agora=None):
    agora=agora or relogio.agora_dt()
    out=[]
    gerado=fila.get("generated_at","")
    try:
        idade=(agora-datetime.fromisoformat(gerado.replace("Z","+00:00"))).total_seconds()/3600
        if idade>IDADE_MAX_HORAS:
            out.append(f"fila.json velho: idade {idade:.1f}h, maximo {IDADE_MAX_HORAS}h, workflow fila-papers parado ou atrasado")
    except Exception:
        out.append("fila.json sem generated_at legivel")
    for nome,d in (fila.get("disciplines") or {}).items():
        if d.get("erro"):
            out.append(f"{nome}: erro {d['erro']}")
        if (d.get("fila") or 0)>0 and idade>IDADE_MAX_HORAS:
            out.append(f"{nome}: inbox com {d['fila']} esperando e dado velho, conferir parada")
    return out
# INDICE-MARCA dragonfly/program/alerta_inbox.py#P02-main
if __name__=="__main__":
    agora=datetime(2026,12,27,14,0,tzinfo=timezone.utc)
    bom={"generated_at":"2026-12-27T13:55:00Z","disciplines":{"Game":{"fila":3,"erro":""}}}
    ruim={"generated_at":"2026-12-27T08:02:20Z","disciplines":{"Game":{"fila":3,"erro":""}}}
    assert alertas(bom,agora)==[]
    assert len(alertas(ruim,agora))==2
    print("self-test ok: dado novo cala, dado velho com fila alerta")
