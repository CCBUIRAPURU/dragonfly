#!/usr/bin/env python3
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 102 | dragonfly/program/conferir_indice_marcas.py | TOP 35 | estado: usado
# Resumo: conferencia automatica indice contra codigo, marca unica
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P01-partes-py | parte partes_py | linha 0069
#   entrada: programas do repo | saida: erros com prova ou ok | quem chama: Auditor 35 e manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P02-partes-js | parte partes_js | linha 0081
#   entrada: programas do repo | saida: erros com prova ou ok | quem chama: Auditor 35 e manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P03-partes-yml | parte partes_yml | linha 0092
#   entrada: programas do repo | saida: erros com prova ou ok | quem chama: Auditor 35 e manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P04-conferir-texto | parte conferir_texto | linha 0102
#   entrada: programas do repo | saida: erros com prova ou ok | quem chama: Auditor 35 e manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P05-arquivos | parte arquivos | linha 0140
#   entrada: programas do repo | saida: erros com prova ou ok | quem chama: Auditor 35 e manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P06-conferir-repo | parte conferir_repo | linha 0148
#   entrada: programas do repo | saida: erros com prova ou ok | quem chama: Auditor 35 e manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P07-self-test | parte self_test | linha 0160
#   entrada: programas do repo | saida: erros com prova ou ok | quem chama: Auditor 35 e manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P08-main | parte main | linha 0174
#   entrada: programas do repo | saida: erros com prova ou ok | quem chama: Auditor 35 e manual
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
# Conferencia automatica indice contra codigo (Paulo, 2026-12-27 09:53).
# Marca unica buscavel aparece duas vezes: entrada do indice no topo e
# comentario colado acima da parte. Reprova marca sem par, duplicada,
# linha errada, parte sem marca e programa sem indice. Excecao: PORTO
# SEGURO e vendor. Sem chamar Cloudflare, cota de 100 mil intacta.
import ast, os, re, sys
EXT = (".py", ".js", ".mjs", ".yml", ".yaml", ".sql", ".toml", ".txt")
# Texto e configuracao nao sao programa, sem indice de marcas (alarme falso llms.txt, 2026-12-27).
EXCECOES_CONFIG = {"llms.txt", "robots.txt", "netlify.toml", "wrangler.toml"}
MARCA = re.compile(r"^\s*(?:#|//|--)\s*INDICE-MARCA\s+(\S+/\S+#P\d+-[a-z0-9-]+)")
INI = re.compile(r"^\s*(?:#|//|--)\s*INDICE-MARCAS-INICIO\b")
FIM = re.compile(r"^\s*(?:#|//|--)\s*INDICE-MARCAS-FIM\b")

# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P01-partes-py
def partes_py(texto):
    try: tree = ast.parse(texto)
    except SyntaxError: return []
    out = []
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.append(min([d.lineno for d in n.decorator_list] + [n.lineno]))
        elif isinstance(n, ast.If) and "__main__" in ast.dump(n.test):
            out.append(n.lineno)
    return out

# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P02-partes-js
def partes_js(linhas):
    out = []
    for i, l in enumerate(linhas, 1):
        if re.match(r"(?:export\s+)?(?:default\s+)?(?:async\s+)?function\s*\*?\s*[A-Za-z_$]", l) or \
           re.match(r"(?:export\s+)?class\s+[A-Za-z_$]", l) or \
           re.match(r"(?:export\s+)?const\s+[A-Za-z_$][\w$]*\s*=\s*(?:async\s*)?(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>", l) or \
           re.match(r"export\s+default\s*\{", l):
            out.append(i)
    return out

# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P03-partes-yml
def partes_yml(linhas):
    out, injobs = [], False
    for i, l in enumerate(linhas, 1):
        if re.match(r"jobs:\s*$", l): injobs = True; continue
        if injobs:
            if re.match(r"  [A-Za-z0-9_-]+:\s*$", l): out.append(i)
            elif l and not l.startswith(" "): injobs = False
    return out

# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P04-conferir-texto
def conferir_texto(repo, rel, texto):
    erros, linhas = [], texto.splitlines()
    if not any(INI.match(l) for l in linhas):
        return [f"{repo}/{rel}: sem indice de marcas no topo"]
    indice, codigo, dentro = {}, {}, False
    for i, l in enumerate(linhas, 1):
        if INI.match(l): dentro = True; continue
        if FIM.match(l): dentro = False; continue
        m = MARCA.match(l)
        if not m: continue
        marca = m.group(1)
        if dentro:
            lm = re.search(r"\|\s*linha\s+(\d+)", l)
            if marca in indice: erros.append(f"{marca}: marca duplicada no indice")
            indice[marca] = int(lm.group(1)) if lm else -1
            if not lm: erros.append(f"{marca}: entrada do indice sem linha")
        else:
            if marca in codigo: erros.append(f"{marca}: marca duplicada no codigo")
            codigo[marca] = i + 1
    for marca, linha in indice.items():
        if marca not in codigo: erros.append(f"{marca}: marca do indice sem par no codigo")
        elif codigo[marca] != linha: erros.append(f"{marca}: linha do indice {linha} diferente da real {codigo[marca]}")
        if not marca.startswith(f"{repo}/{rel}#"): erros.append(f"{marca}: marca nao bate repo e caminho {repo}/{rel}")
    for marca in codigo:
        if marca not in indice: erros.append(f"{marca}: marca no codigo sem entrada no indice")
    if rel.endswith(".py"): reais = partes_py(texto)
    elif rel.endswith((".js", ".mjs")): reais = partes_js(linhas)
    elif rel.endswith((".yml", ".yaml", ".txt")): reais = partes_yml(linhas)
    else: reais = []
    if reais:
        marcadas = set(codigo.values())
        for ln in reais:
            if ln not in marcadas: erros.append(f"{repo}/{rel}: parte na linha {ln} sem marca")
    elif not codigo:
        erros.append(f"{repo}/{rel}: nenhuma parte marcada")
    return erros

# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P05-arquivos
def arquivos(raiz):
    for base, dirs, nomes in os.walk(raiz):
        dirs[:] = [d for d in dirs if d not in (".git", "vendor", "__pycache__") and "PORTO SEGURO" not in d]
        for nome in sorted(nomes):
            if nome.endswith(EXT) and nome != "github_direct.py" and nome not in EXCECOES_CONFIG:
                yield os.path.join(base, nome)

# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P06-conferir-repo
def conferir_repo(repo, raiz):
    erros, total = [], 0
    for caminho in arquivos(raiz):
        rel = os.path.relpath(caminho, raiz)
        if not (rel.startswith(("program/", ".github/", "estenotipia/")) or "/" not in rel):
            continue
        total += 1
        texto = open(caminho, encoding="utf-8", errors="replace").read()
        erros += conferir_texto(repo, rel, texto)
    return total, erros

# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P07-self-test
def self_test():
    bom = ("# INDICE-MARCAS-INICIO\n"
           "# INDICE-MARCA dragonfly/program/x.py#P01-f | parte f | linha 0005\n"
           "# INDICE-MARCAS-FIM\n"
           "# INDICE-MARCA dragonfly/program/x.py#P01-f\n"
           "def f():\n    return 1\n")
    assert conferir_texto("dragonfly", "program/x.py", bom) == [], "bom tinha que passar"
    assert conferir_texto("dragonfly", "program/x.py", bom.replace("# INDICE-MARCA dragonfly/program/x.py#P01-f\ndef", "def")), "marca removida tinha que barrar"
    assert conferir_texto("dragonfly", "program/x.py", bom.replace("linha 0005", "linha 0009")), "linha trocada tinha que barrar"
    assert conferir_texto("dragonfly", "program/x.py", bom + "# INDICE-MARCA dragonfly/program/x.py#P01-f\n"), "marca duplicada tinha que barrar"
    print("SELF-TEST OK bom passa, ruim barra 3 de 3")
    return 0

# INDICE-MARCA dragonfly/program/conferir_indice_marcas.py#P08-main
if __name__ == "__main__":
    if "--self-test" in sys.argv: sys.exit(self_test())
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    total, erros = conferir_repo("dragonfly", raiz)
    for e in erros: print("ERRO", e)
    print(f"arquivos {total} erros {len(erros)}")
    sys.exit(1 if erros else 0)
