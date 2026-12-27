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
import argparse, base64, json, subprocess, sys
INDICE_REPO="MATEMATICO10"; INDICE_PATH="relatorios/README-COMPLETO.md"
def gh(*a, inp=None):
    r=subprocess.run(["gh","api",*a],input=inp,capture_output=True,text=True)
    if r.returncode: raise SystemExit("gh erro: "+r.stderr[:400])
    return r.stdout
def get(repo,path):
    d=json.loads(gh(f"repos/andradepsa/{repo}/contents/{path}"))
    return base64.b64decode(d["content"]).decode(), d["sha"]
def put(repo,path,text,sha,msg):
    body=json.dumps({"message":msg,"content":base64.b64encode(text.encode()).decode(),"sha":sha})
    return json.loads(gh(f"repos/andradepsa/{repo}/contents/{path}","-X","PUT","--input","-",inp=body))["commit"]["sha"][:7]
def buscar(termo, indice):
    return [l for l in indice.split("\n") if termo.lower() in l.lower()]
def main():
    p=argparse.ArgumentParser(); p.add_argument("--buscar"); p.add_argument("--aplicar",action="store_true")
    p.add_argument("--repo"); p.add_argument("--arquivo"); p.add_argument("--de"); p.add_argument("--para")
    p.add_argument("--registro",default=""); p.add_argument("--dry-run",action="store_true")
    a=p.parse_args()
    indice,isha=get(INDICE_REPO,INDICE_PATH)
    if a.buscar:
        linhas=buscar(a.buscar,indice)
        print("\n".join(linhas[:40]) if linhas else "NAO ACHOU no indice unico: "+a.buscar)
        return 0 if linhas else 2
    if not a.aplicar: p.print_help(); return 2
    alvo=f"{a.repo}/{a.arquivo}" if a.repo!="dragonfly" else a.arquivo
    if "PORTO" in a.arquivo.upper() or "github_direct" in a.arquivo or "vendor" in a.arquivo:
        print("BARRADO: PORTO SEGURO ou vendor fora do indice comanda"); return 3
    if a.arquivo not in indice:
        print("BARRADO: arquivo nao esta no indice unico, registra primeiro:",a.arquivo); return 3
    texto,sha=get(a.repo,a.arquivo)
    if texto.count(a.de)!=1:
        print(f"BARRADO: trecho de aparece {texto.count(a.de)} vezes, tem que ser 1"); return 3
    novo=texto.replace(a.de,a.para)
    msg=f"Indice comanda: {a.arquivo} pelo indice unico"
    if a.dry_run:
        print("DRY-RUN bom: achou no indice, trecho unico, aplicaria em",alvo); return 0
    c1=put(a.repo,a.arquivo,novo,sha,msg)
    reg=(f"\n- Indice comanda {a.registro}: arquivo {a.repo}/{a.arquivo} commit {c1}, "
         f"alteracao pelo indice unico, sem apagar, PORTO SEGURO fora.\n")
    indice2,isha2=get(INDICE_REPO,INDICE_PATH)
    c2=put(INDICE_REPO,INDICE_PATH,indice2.rstrip()+"\n"+reg,isha2,msg+f" arquivo {c1}")
    # prova: reler arquivo e indice
    conf,_=get(a.repo,a.arquivo); conf_i,_=get(INDICE_REPO,INDICE_PATH)
    ok=a.para in conf and c1 in conf_i
    print(f"arquivo commit {c1} indice commit {c2} prova {'OK arquivo mudou e indice bate' if ok else 'FALHOU'}")
    return 0 if ok else 4
if __name__=="__main__": sys.exit(main())
