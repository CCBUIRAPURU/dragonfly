# INDICE dragonfly/program/testar_barreiras_loteB.py AUX 119 TOP 17
# P01-prova caso bom passa e caso ruim barra, 60 itens
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 America/Sao_Paulo)
# AUX 119 | dragonfly/program/testar_barreiras_loteB.py | TOP 17 | estado: usado
# Resumo: indice de marcas conferido pelo Auditor 35
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/testar_barreiras_loteB.py#P01-prova | parte registro_bom | linha 0036
#   entrada: dados da parte registro_bom | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
# Teste lote B: caso bom passa, caso ruim barra, item a item. 2026-12-27.
import copy
import json

from barreiras_loteB import (SPEC, verificar, buscar_texto, relacionados,
                             bibtex, ris, checksum_ok, calibracao,
                             margem_erro, cobertura_temas)

# Valores bons explicitos onde o campo nao e texto livre.
BOM = {
    "desvio_segundos": 5, "contraste_minimo": 7.0, "tipo": "empirico",
    "numero_resumo": 42, "numero_corpo": 42, "numero_tabela": 42,
    "numero_conclusao": 42, "unidade": "mg", "amostra": 120,
    "desenho": "observacional", "linguagem_conclusao": "suggests an association within the studied sample",
    "primarias": 8, "secundarias": 2, "idade_media_anos": 6,
    "maior_concentracao_fonte": 0.2, "referencias_total": 20,
    "referencias_dragonfly": 2, "nota": 91, "capacidade_medida": 10,
    "carga_atribuida": 6,
}


# INDICE-MARCA dragonfly/program/testar_barreiras_loteB.py#P01-prova
def registro_bom(item):
    reg = {}
    for campo in SPEC[item][2]:
        reg[campo] = BOM.get(campo, "registrado e conferido")
    return reg


resultados = {}
for item in sorted(SPEC):
    bom = registro_bom(item)
    ruim = copy.deepcopy(bom)
    ruim[SPEC[item][2][0]] = ""
    resultados[item] = {
        "bom_passa": verificar(item, bom) == [],
        "ruim_barra": len(verificar(item, ruim)) > 0,
        "erro_ruim": verificar(item, ruim)[0] if verificar(item, ruim) else "",
    }

# Testes substantivos, escritos a mao, fora do molde de presenca.
extras = {}
r = registro_bom(128); r["numero_conclusao"] = 43
extras["128_numero_diverge_barra"] = len(verificar(128, r)) > 0
r = registro_bom(129); r["linguagem_conclusao"] = "this proves that the treatment causes recovery in all patients"
extras["129_causal_desenho_fraco_barra"] = len(verificar(129, r)) > 0
r = registro_bom(136); r["referencias_dragonfly"] = 15
extras["136_autocitacao_acima_limite_barra"] = len(verificar(136, r)) > 0
r = registro_bom(110); r["desvio_segundos"] = 600
extras["110_relogio_10min_barra"] = len(verificar(110, r)) > 0
r = registro_bom(132); r["primarias"] = 1; r["secundarias"] = 9
extras["132_secundaria_dominando_barra"] = len(verificar(132, r)) > 0
extras["desconhecido_barra_fail_closed"] = len(verificar(9999, {})) > 0

papers = [
    {"slug": "a", "title": "Function growth", "abstract": "function function", "body": "number", "keywords": ["function", "growth"]},
    {"slug": "b", "title": "Geometry basics", "abstract": "geometry", "body": "triangle", "keywords": ["geometry"]},
    {"slug": "c", "title": "Growth models", "abstract": "growth", "body": "function", "keywords": ["growth", "models"]},
]
extras["138_busca_sinonimo_pt_acha_en"] = buscar_texto(papers, "funcao")[0] == "a"
extras["138_busca_sem_termo_vazia"] = buscar_texto(papers, "zzz") == []
extras["139_relacionados_por_chave"] = relacionados(papers[0], papers) == ["c"]
p = {"slug": "a", "title": "Function growth", "code": "Dragonfly-AAAAAAAAAAAA"}
extras["122_bibtex_com_codigo"] = "Dragonfly-AAAAAAAAAAAA" in bibtex(p)
extras["122_ris_com_codigo"] = "Dragonfly-AAAAAAAAAAAA" in ris(p)
extras["123_checksum_bom"] = checksum_ok(b"paper", __import__("hashlib").sha256(b"paper").hexdigest())
extras["123_checksum_adulterado_barra"] = not checksum_ok(b"paperX", __import__("hashlib").sha256(b"paper").hexdigest())
cal = calibracao([(True, True), (True, False), (False, True), (False, False)])
extras["144_calibracao_fp_fn"] = cal == {"n": 4, "falso_positivo": 1, "falso_negativo": 1}
extras["145_margem_400"] = margem_erro(400) == 0.049
extras["145_margem_cai_com_amostra"] = margem_erro(10000, 30000) < margem_erro(400, 30000)
cob = cobertura_temas(["algebra", "game", "logic"], {"algebra": 150, "logic": 3})
extras["146_buraco_e_saturacao"] = cob == {"buracos": ["game"], "saturados": ["algebra"]}

total = len(resultados)
bons = sum(1 for v in resultados.values() if v["bom_passa"])
ruins = sum(1 for v in resultados.values() if v["ruim_barra"])
extras_ok = sum(1 for v in extras.values() if v)
saida = {"itens": total, "bom_passa": bons, "ruim_barra": ruins,
         "extras": extras, "extras_ok": extras_ok, "extras_total": len(extras),
         "por_item": resultados}
open("resultado-testes.json", "w").write(json.dumps(saida, ensure_ascii=False, indent=1))
print(f"ITENS {total} BOM_PASSA {bons} RUIM_BARRA {ruins} EXTRAS {extras_ok}/{len(extras)}")
assert bons == total and ruins == total and extras_ok == len(extras)
