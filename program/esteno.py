#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/esteno.py | fora da linha, pausado | Auditor confere pelo TOP
# Resumo: estenotipia economia de token, pausada e guardada.
# Partes e funcoes, linha exata:
#   expandir linha 0035
#   medir linha 0052
# Entrada: texto repetido.
# Saida: texto curto.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 52 | dragonfly/program/esteno.py | fora da linha | estado: pausado e guardado
# Resumo: estenotipia economia de token
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/esteno.py#P01-expandir | parte expandir | linha 0059
#   entrada: acordes | saida: texto expandido | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do fora da linha, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/esteno.py#P02-medir | parte medir | linha 0077
#   entrada: acordes | saida: texto expandido | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do fora da linha, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/esteno.py#P03-main | parte main | linha 0086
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
_dic_path = BASE / "esteno-dicionario.json"
if not _dic_path.exists():
    _dic_path = BASE / "dicionario.json"
DIC = json.loads(_dic_path.read_text(encoding="utf-8"))

# INDICE-MARCA dragonfly/program/esteno.py#P01-expandir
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

# INDICE-MARCA dragonfly/program/esteno.py#P02-medir
def medir(nome: str, texto: str) -> dict:
    return {
        "nome": nome,
        "caracteres": len(texto),
        "palavras": len(texto.split()),
        "tokens_aprox": math.ceil(len(texto) / 4),
    }

# INDICE-MARCA dragonfly/program/esteno.py#P03-main
if __name__ == "__main__":
    entrada = Path(sys.argv[1]).read_text(encoding="utf-8")
    saida = expandir(entrada)
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(saida, encoding="utf-8")
    else:
        sys.stdout.write(saida)
    if "--medir" in sys.argv:
        _orig = BASE / "exemplo-original.txt"
        original = _orig.read_text(encoding="utf-8") if _orig.exists() else saida
        dic_txt = _dic_path.read_text(encoding="utf-8")
        a, b, d = medir("acordes", entrada), medir("inteiro", original), medir("dicionario", dic_txt)
        igual = saida == original
        eco = 100 * (1 - a["tokens_aprox"] / b["tokens_aprox"])
        quebra = math.ceil(d["tokens_aprox"] / max(1, b["tokens_aprox"] - a["tokens_aprox"]))
        print(f"\nMEDICAO acordes={a} inteiro={b} dicionario={d}")
        print(f"MEDICAO texto_final_igual_ao_original={igual} economia_tokens_pct={eco:.1f} "
              f"papers_para_pagar_dicionario={quebra}", file=sys.stderr)
