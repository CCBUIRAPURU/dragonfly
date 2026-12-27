#!/usr/bin/env python3
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 15:54 America/Sao_Paulo)
# AUX 121 | dragonfly/program/indice_comanda.py | indice comanda | estado: usado
# Resumo: busca no indice unico, aplica alteracao no arquivo apontado, commit arquivo e indice juntos
# INDICE-MARCA dragonfly/program/indice_comanda.py#P01-buscar | parte buscar | entrada: termo | saida: linhas do indice unico | quem chama: IA da equipe
#   erro que pega: alterar arquivo fora do indice, PORTO SEGURO ou vendor
#   teste: bom acha AUX 120 relogio, ruim termo inexistente e PORTO SEGURO barra
#   dependencia: gh logado, fonte unica MATEMATICO10 relatorios README-COMPLETO.md
#   proibicao: nao apagar, nao chamar Cloudflare vazio, PORTO SEGURO fora
#   volta atras: versao anterior no Git, sem apagar registro
# INDICE-MARCA dragonfly/program/indice_comanda.py#P02-aplicar | parte aplicar | entrada: repo arquivo de para registro | saida: commits arquivo e indice | quem chama: IA com ordem de Paulo
# INDICE-MARCA dragonfly/program/indice_comanda.py#P03-primeira-vez | parte primeira vez | entrada: termo com acento sinonimo ingles ou --ajuda-primeira-vez | saida: linhas ou roteiro | quem chama: IA primeira vez | erro que pega: chute sem exemplo, busca falhando acento | teste: bom relógio horario clock acha AUX 120, ruim orienta proximo passo | dependencia: fonte unica | proibicao: sem apagar segredo Cloudflare vazio | volta atras: versao anterior Git
# INDICE-MARCA dragonfly/program/indice_comanda.py#P04-recursivo-novamente | parte melhoria recursiva novamente | entrada: frase sinonimo, aplicar validado, --teste | saida: busca ordenada, previa dry-run, autoteste | quem chama: IA primeira vez | erro que pega: frase sinonimo, segredo, registro sem quem, estado parcial, conflito 409 | teste: --teste bom passa ruim barra sem escrita Cloudflare | dependencia: fonte unica gh | proibicao: sem apagar segredo PORTO SEGURO vendor | volta atras: versao anterior Git
# INDICE-MARCAS-FIM
"""Indice comanda (Paulo 2026-12-27): voce busca no indice e da commit pelo indice.
Uso:
  indice_comanda.py --buscar relogio
  indice_comanda.py --aplicar --repo dragonfly --arquivo program/relogio.py --de "X" --para "Y" --registro "texto dia hora quem" [--dry-run]
Regras: arquivo tem que estar no indice unico; PORTO SEGURO e vendor barrados;
nada apagado; alteracao pontual de->para uma vez; commit do arquivo e commit
do indice com a mesma mensagem e registro no fim da fonte unica. Repos
diferentes nao tem commit unico no GitHub, entao sao dois commits irmaos com
a mesma mensagem apontando um para o outro."""
import argparse, base64, json, re, subprocess, sys, unicodedata
SINONIMOS={'horario':'relogio','hora':'relogio','data':'relogio','tempo':'relogio','clock':'relogio','index':'indice','mapa':'indice','catalogo':'indice','queue':'fila','espera':'fila','diagnostic':'diagnostico','saude':'diagnostico','poster':'postador','envio':'postador','watcher':'vigia','monitor':'vigia','quality':'qualidade','page':'pagina','code':'codigo','identifier':'identificador','copia':'backup','seguranca':'backup','audit':'auditoria','conferencia':'auditoria','paper':'artigo','artigo':'paper','book':'livro','course':'curso','revenue':'ganho','sleep':'hibernar','topic':'tema','reference':'referencia','subject':'disciplina','chart':'organograma','log':'registro','proof':'prova','test':'teste','cheia':'volume','pasta':'volume'}
def _norm(s):
 return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c))
INDICE_REPO="MATEMATICO10"; INDICE_PATH="relatorios/README-COMPLETO.md"
class GhErro(Exception): pass
def gh(*a, inp=None):
    r=subprocess.run(["gh","api",*a],input=inp,capture_output=True,text=True)
    if r.returncode:
        e=r.stderr[:400]
        if "401" in e or "not logged" in e.lower(): passo="proximo passo: login do dono na tela, nunca token no chat"
        elif "403" in e: passo="proximo passo: sem escrita aqui, prepara alteracao e registro e manda dono com escrita, nao inventa commit"
        elif "409" in e: passo="conflito 409: reler uma vez e reaplicar uma vez"
        else: passo="proximo passo: conferir rede e tentar uma vez, sem repetir em loop"
        raise GhErro("gh erro: "+e+" | "+passo)
    return r.stdout
def get(repo,path):
    d=json.loads(gh(f"repos/andradepsa/{repo}/contents/{path}"))
    return base64.b64decode(d["content"]).decode(), d["sha"]
def put(repo,path,text,sha,msg):
    body=json.dumps({"message":msg,"content":base64.b64encode(text.encode()).decode(),"sha":sha})
    return json.loads(gh(f"repos/andradepsa/{repo}/contents/{path}","-X","PUT","--input","-",inp=body))["commit"]["sha"][:7]
def buscar(termo, indice):
    palavras=[SINONIMOS.get(w,w) for w in _norm(termo).split()]
    linhas=[l for l in indice.split('\n') if all(w in _norm(l) for w in palavras)]
    def ordem(l):
        n=_norm(l)
        return (0 if ("aux " in n or "top " in n or "auditor " in n) and "|" in l else 1 if l.startswith("-") or l.startswith("#") else 2)
    return sorted(linhas, key=ordem)
SEGREDO=re.compile(r"(ghp_|gho_|github_pat_|AKIA|-----BEGIN|api[_-]?key\s*[:=]|bearer\s+\S+|senha\s*[:=]|token\s*[:=])",re.I)
def tem_segredo(*textos): return any(t and SEGREDO.search(t) for t in textos)
def main():
    p=argparse.ArgumentParser(); p.add_argument("--buscar"); p.add_argument("--aplicar",action="store_true")
    p.add_argument("--repo"); p.add_argument("--arquivo"); p.add_argument("--de"); p.add_argument("--para")
    p.add_argument("--registro",default=""); p.add_argument("--quem",default=""); p.add_argument("--limite",type=int,default=40); p.add_argument("--teste",action="store_true"); p.add_argument("--dry-run",action="store_true"); p.add_argument("--ajuda-primeira-vez",action="store_true"); p.add_argument("--exemplo",action="store_true")
    a=p.parse_args()
    if a.ajuda_primeira_vez or a.exemplo:
        print("PRIMEIRA VEZ: 1 buscar termo ou frase (sem acento, sinonimo vale, ex horario unico) ou --teste autoteste sem escrita 2 abrir arquivo e marca INDICE-MARCA 3 conferir TOP dono etapa AUX auxiliar estado 4 dry-run ensaio sem gravar 5 aplicar real commit arquivo e indice juntos 6 provar relendo e ao vivo, registrar dia hora quem pelo relogio unico AUX 120.\nExemplos: indice_comanda.py --buscar relógio | --buscar horario | --buscar clock\nindice_comanda.py --aplicar --repo dragonfly --arquivo program/relogio.py --de X --para Y --registro 'dia hora quem' --dry-run\nProibido: apagar, trocar numero, outro indice, PORTO SEGURO vendor, segredo no indice, Cloudflare vazio, pronto sem prova. Codigo pronto publicado e prova funcionamento sao separados. Sem escrita: prepara e manda dono com escrita, nao inventa commit.")
        return 0
    try: indice,isha=get(INDICE_REPO,INDICE_PATH)
    except GhErro as e: print(e); return 5
    if a.teste:
        bom=all(any("AUX 120" in l for l in buscar(t,indice)) for t in ["relógio","horario unico","clock"])
        ruim=not buscar("termo-que-nao-existe-xyz",indice)
        seg=tem_segredo("token: abc"); igual=True
        print(f"TESTE bom busca frase sinonimo {'passa' if bom else 'FALHA'} | ruim nao achou {'barra' if ruim else 'FALHA'} | segredo {'barra' if seg else 'FALHA'} | PORTO SEGURO barra na validacao aplicar | sem escrita sem Cloudflare")
        return 0 if bom and ruim and seg else 4
    if a.buscar:
        linhas=buscar(a.buscar,indice)
        print("\n".join(linhas[:a.limite])+(f"\n({len(linhas)} linhas, refine o termo ou --limite maior)" if len(linhas)>a.limite else "") if linhas else "NAO ACHOU no indice unico: "+a.buscar+" | proximo passo: tente sinonimo portugues ingles sem acento, ou registre item novo no fim da categoria certa com numero novo")
        return 0 if linhas else 2
    if not a.aplicar: p.print_help(); return 2
    if not all([a.repo,a.arquivo,a.de,a.para]) or a.de==a.para:
        print("BARRADO: repo arquivo de para obrigatorios e de diferente para | proximo passo: dry-run com trecho unico"); return 3
    if a.arquivo.startswith("/") or ".." in a.arquivo.split("/"):
        print("BARRADO: caminho relativo sem .. | proximo passo: caminho como esta no indice"); return 3
    if tem_segredo(a.de,a.para,a.registro):
        print("BARRADO: segredo no texto, valor nao mostrado | proximo passo: tirar segredo, cofre ou tela do dono"); return 3
    quem=a.quem or (a.registro if "@" in a.registro else "")
    if "@" not in quem:
        print("BARRADO: registro sem quem | proximo passo: --quem seu-email ou registro com dia hora e seu e-mail, data pelo relogio unico AUX 120"); return 3
    if a.repo not in indice:
        print("BARRADO: repo nao esta no indice unico | proximo passo: registra repo primeiro fim categoria certa"); return 3
    alvo=f"{a.repo}/{a.arquivo}" if a.repo!="dragonfly" else a.arquivo
    if "PORTO" in a.arquivo.upper() or "github_direct" in a.arquivo or "vendor" in a.arquivo:
        print("BARRADO: PORTO SEGURO ou vendor fora do indice comanda"); return 3
    if not re.search(r"(?<![\w/.-])"+re.escape(a.arquivo)+r"(?![\w/.-])",indice):
        print("BARRADO: arquivo nao esta no indice unico, registra primeiro no fim da categoria certa numero novo:",a.arquivo); return 3
    try: texto,sha=get(a.repo,a.arquivo)
    except GhErro as e: print(e); return 5
    if texto.count(a.de)!=1:
        print(f"BARRADO: trecho de aparece {texto.count(a.de)} vezes, tem que ser 1"); return 3
    novo=texto.replace(a.de,a.para)
    msg=f"Indice comanda: {a.arquivo} pelo indice unico"
    if a.dry_run:
        print("DRY-RUN bom sem gravar: achou no indice, trecho unico, aplicaria em",alvo,"\nantes:",a.de[:200],"\ndepois:",a.para[:200],"\ncommits que sairiam: arquivo e indice irmaos"); return 0
    try: c1=put(a.repo,a.arquivo,novo,sha,msg)
    except GhErro as e:
        if "409" not in str(e): print(e); return 5
        texto,sha=get(a.repo,a.arquivo)
        if a.para in texto and a.de not in texto: print("conflito 409 relido: ja aplicado, nao reaplicar"); return 4
        if texto.count(a.de)!=1: print("BARRADO conflito 409 relido: trecho nao unico, para sem loop"); return 3
        c1=put(a.repo,a.arquivo,texto.replace(a.de,a.para),sha,msg)
    reg=(f"\n- Indice comanda {a.registro}: arquivo {a.repo}/{a.arquivo} commit {c1}, "
         f"alteracao pelo indice unico, sem apagar, PORTO SEGURO fora.\n")
    try:
        indice2,isha2=get(INDICE_REPO,INDICE_PATH)
        c2=put(INDICE_REPO,INDICE_PATH,indice2.rstrip()+"\n"+reg,isha2,msg+f" arquivo {c1}")
    except GhErro as e:
        print(f"ESTADO PARCIAL arquivo ja mudou commit {c1}, indice nao: nao reaplicar arquivo, so completar registro no indice | {e}"); return 6
    # prova: reler arquivo e indice
    conf,_=get(a.repo,a.arquivo); conf_i,_=get(INDICE_REPO,INDICE_PATH)
    ok=a.para in conf and c1 in conf_i
    print(f"arquivo commit {c1} indice commit {c2} prova {'OK arquivo mudou e indice bate' if ok else 'FALHOU'}")
    return 0 if ok else 4
if __name__=="__main__": sys.exit(main())
