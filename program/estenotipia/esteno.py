#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/estenotipia/esteno.py | fora da linha, pausado
# Resumo: estenotipia economia de token, pausada e guardada.
# Partes e funcoes, linha exata:
#   expandir linha 0056
#   medir linha 0074
# Entrada: texto repetido.
# Saida: texto curto.
# Quem chama: manual, pausado.
# Erro que pega: nenhum em producao, fora da linha.
# Teste: manual em sombra.
# Dependencia: dicionario local.
# Cloudflare: proibido chamar, cota de 100 mil intacta.
# Volta atras: versao anterior no Git.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 54 | dragonfly/program/estenotipia/esteno.py | fora da linha | estado: pausado e guardado
# Resumo: estenotipia economia de token copia na pasta estenotipia
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/estenotipia/esteno.py#P01-expandir | parte expandir | linha 0056
#   entrada: acordes | saida: texto expandido | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do fora da linha, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/estenotipia/esteno.py#P02-medir | parte medir | linha 0074
#   entrada: acordes | saida: texto expandido | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do fora da linha, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/estenotipia/esteno.py#P03-main | parte main | linha 0083
#   entrada: acordes | saida: texto expandido | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do fora da linha, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Estenotipia Dragonfly: igual ao aparelho do tribunal.

A IA escreve so o acorde curto (poucas letras juntas, como apertar
poucas teclas ao mesmo tempo). O programa expande cada acorde para a
palavra ou frase inteira do dicionario. Acorde desconhecido = erro,
nunca chute. Palavra nova ou rara vai literal, com = na frente
(ex.: =photosynthesis), igual soletrar no aparelho.
"""
import json, sys, math, re
from pathlib import Path

BASE = Path(__file__).parent
DIC = json.loads((BASE / "dicionario.json").read_text(encoding="utf-8"))

# INDICE-MARCA dragonfly/program/estenotipia/esteno.py#P01-expandir
def expandir(texto: str) -> str:
    linhas = []
    for linha in texto.splitlines():
        if not linha.strip():
            linhas.append("")
            continue
        partes = []
        for acorde in linha.split():
            if acorde.startswith("="):
                partes.append(acorde[1:])
            elif acorde in DIC:
                partes.append(DIC[acorde])
            else:
                raise SystemExit(f"ERRO: acorde desconhecido: {acorde}")
        linhas.append(" ".join(partes))
    return "\n".join(linhas) + "\n"

# INDICE-MARCA dragonfly/program/estenotipia/esteno.py#P02-medir
def medir(nome: str, texto: str) -> dict:
    return {
        "nome": nome,
        "caracteres": len(texto),
        "palavras": len(texto.split()),
        "tokens_aprox": math.ceil(len(texto) / 4),
    }

# INDICE-MARCA dragonfly/program/estenotipia/esteno.py#P03-main
if __name__ == "__main__":
    entrada = Path(sys.argv[1]).read_text(encoding="utf-8")
    saida = expandir(entrada)
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(saida, encoding="utf-8")
    else:
        sys.stdout.write(saida)
    if "--medir" in sys.argv:
        original = (BASE / "exemplo-original.txt").read_text(encoding="utf-8")
        dic_txt = (BASE / "dicionario.json").read_text(encoding="utf-8")
        a, b, d = medir("acordes", entrada), medir("inteiro", original), medir("dicionario", dic_txt)
        igual = saida == original
        eco = 100 * (1 - a["tokens_aprox"] / b["tokens_aprox"])
        quebra = math.ceil(d["tokens_aprox"] / max(1, b["tokens_aprox"] - a["tokens_aprox"]))
        print(f"\nMEDICAO acordes={a} inteiro={b} dicionario={d}")
        print(f"MEDICAO texto_final_igual_ao_original={igual} economia_tokens_pct={eco:.1f} "
              f"papers_para_pagar_dicionario={quebra}", file=sys.stderr)
