# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 109 | dragonfly/program/marcar_superado.py | TOP 25 | estado: usado, correcao lacunas 2026-12-27 10:57
# Resumo: marca trecho velho superado sem apagar historico
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/marcar_superado.py#P01-marcar | parte marcar | linha 0029
#   entrada: dado do dono nomeado | saida: correcao ou lista de erros | quem chama: workflow testes-linha ou dono
#   erro que pega: caso ruim da lacuna, com prova, nunca silencio
#   teste: caso bom passa e caso ruim barra na rodada testes-linha
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/marcar_superado.py#P02-main | parte main | linha 0038
#   entrada: dados da parte main | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
# Patch fonte unica: marcar trecho velho como superado sem apagar historico
# Uso: python3 17-marcar-superado.py README-COMPLETO.md
import sys
REGRAS=[
 ("fila de até 20.000","VIGENTE: fila de um milhao, tudo na fila, nada de reserva. Trecho abaixo e historico superado."),
 ("fila instalada 20.000","VIGENTE: fila de um milhao, tudo na fila. Trecho abaixo e historico superado."),
 ("check-central PAUSADO","VIGENTE: check-central active e falhando em 2026-12-27, ver item 12. Trecho abaixo e historico superado."),
 ("Auditores 1 a 34","VIGENTE: TOP 1 a 35 e Auditor 1 a 35. Trecho abaixo e historico superado."),
]
MARCA="> SUPERADO 2026-12-27: "
# INDICE-MARCA dragonfly/program/marcar_superado.py#P01-marcar
def marcar(texto):
    linhas=texto.splitlines(); out=[]; n=0
    for linha in linhas:
        for padrao,nota in REGRAS:
            if padrao in linha and not (out and out[-1].startswith(MARCA)):
                out.append(MARCA+nota); n+=1; break
        out.append(linha)
    return "\n".join(out)+"\n", n
# INDICE-MARCA dragonfly/program/marcar_superado.py#P02-main
if __name__=="__main__":
    if "--self-test" in sys.argv:
        t="fila de até 20.000 papers\ncheck-central PAUSADO ontem\n"
        novo,n=marcar(t); assert n==2 and "SUPERADO" in novo
        novo2,n2=marcar(novo); assert n2==0, "idempotente"
        print("self-test ok: marca velho, segunda rodada nao duplica")
    else:
        p=sys.argv[1]; novo,n=marcar(open(p,encoding="utf-8").read())
        open(p,"w",encoding="utf-8").write(novo); print(f"marcados {n}")
