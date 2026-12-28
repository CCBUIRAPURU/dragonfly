#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/liberar_lote_local.py | TOP 10 fila da maquina | Auditor confere pelo TOP
# Resumo: libera lote local para a fila.
# Partes e funcoes, linha exata:
#   conferir linha 0055
#   main linha 0065
# Entrada: papers locais.
# Saida: lote na fila.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 68 | dragonfly/program/liberar_lote_local.py | TOP 10 | estado: usado pontual
# Resumo: libera lote local para fila
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/liberar_lote_local.py#P01-conferir | parte conferir | linha 0055
#   entrada: papers locais | saida: lote na fila | quem chama: manual na maquina
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/liberar_lote_local.py#P02-main | parte main | linha 0065
#   entrada: papers locais | saida: lote na fila | quem chama: manual na maquina
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/liberar_lote_local.py#P03-main | parte main | linha 0104
#   entrada: papers locais | saida: lote na fila | quem chama: manual na maquina
#   erro que pega: divergencia desta parte contra o esperado do TOP 10, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Liberador local oficial Dragonfly (Paulo 2026-12-22).
Le o pacote exportado pela pagina oficial submit.html (fila local de cada IA), confere de novo,
libera ate 50 papers NO TOTAL por rodada de 5 minutos por IA, somando todas as disciplinas e dividindo os 50 entre elas (2 disciplinas: 25 e 25; 14: tambem dividir os 50), nunca 50 de cada disciplina, nunca 700, nunca tudo de uma vez. Correcao Paulo 2026-12-23 00:28 America/Sao_Paulo, testado local antes de subir.
Escalonamento por MMC: janela global de 5 min; com N IAs, periodo N*5, deslocamento (i-1)*5,
ciclo MMC N*5, nenhuma IA coincide, de 1 a 100. Intervalos diferentes: ciclo = MMC dos intervalos.
Sem --enviar: simulacao, nao grava nem faz push. Com --enviar e --base com clones locais
dragonfly-<disciplina>, grava em article-inbox e faz um commit/push por lote pelo caminho atual.
Se o GitHub avisar/limitar/barrar, para e manda aumentar o intervalo. Sem chave neste arquivo:
usa o git ja autenticado na maquina da IA. Nao altera publish_batch, workflow, indexador nem verificador."""
import argparse, json, math, re, subprocess, sys, time
from collections import defaultdict
from pathlib import Path
DISC={'Mathematics':'mathematics','Portuguese':'portuguese','English':'english','Chemistry':'chemistry','Physics':'physics','History':'history','Geography':'geography','Biology':'biology','Philosophy':'philosophy','Sociology':'sociology','Literature':'literature','General Knowledge':'general-knowledge','Computer Science':'computer-science','Game':'game'}
# INDICE-MARCA dragonfly/program/liberar_lote_local.py#P01-conferir
def conferir(a):
    e=[]
    if not re.fullmatch(r'[a-z0-9-]{8,100}',a.get('slug','')): e.append('slug')
    if not 30<=len(a.get('title',''))<=160: e.append('title')
    if a.get('discipline') not in DISC: e.append('discipline')
    if a.get('orcid')!='0009-0007-6299-2008': e.append('orcid')
    if not 150<=len((a.get('abstract') or '').split())<=250: e.append('abstract')
    if not a.get('sections') or not a.get('references'): e.append('sections/references')
    return e
# INDICE-MARCA dragonfly/program/liberar_lote_local.py#P02-main
def main():
    p=argparse.ArgumentParser();p.add_argument('pacote');p.add_argument('--base',default='.');p.add_argument('--intervalo-minutos',type=float,default=5);p.add_argument('--total','--por-disciplina',dest='total',type=int,default=50);p.add_argument('--ia',type=int,default=1);p.add_argument('--total-ias',type=int,default=1);p.add_argument('--enviar',action='store_true');args=p.parse_args()
    if not 1<=args.total<=50 or args.intervalo_minutos<5: sys.exit('Limite: no maximo 50 papers NO TOTAL por rodada, somando todas as disciplinas.')     
    if not 1<=args.ia<=args.total_ias<=100: sys.exit('Use --ia entre 1 e --total-ias, total de 1 a 100.')
    periodo=args.total_ias*args.intervalo_minutos;deslocamento=(args.ia-1)*args.intervalo_minutos;ciclo=math.lcm(int(periodo),int(args.intervalo_minutos)) if float(periodo).is_integer() else periodo
    print(f'IA {args.ia}/{args.total_ias}: deslocamento {deslocamento} min, periodo {periodo} min, ciclo MMC {ciclo} min, sem coincidir com as outras.')
    dados=json.loads(Path(args.pacote).read_text(encoding='utf-8'));artigos=dados.get('artigos',dados if isinstance(dados,list) else [])
    por=defaultdict(list)
    for a in artigos:
        e=conferir(a)
        if e: print('REJEITADO na reconferencia:',a.get('slug'),e)
        else: por[a['discipline']].append(a)
    if args.enviar and deslocamento: print(f'Aguardando deslocamento de {deslocamento} minutos...');time.sleep(deslocamento*60)
    rodada=1
    while any(por.values()):
        print(f'Rodada {rodada}: ate {args.total} papers NO TOTAL somando todas as disciplinas e dividindo entre elas, intervalo {args.intervalo_minutos} min')
        listas={disc:lista[:] for disc,lista in por.items()};lote_por_disc=defaultdict(list);discs=list(listas);i=0
        while sum(len(v) for v in lote_por_disc.values())<args.total and any(listas.values()):
            disc=discs[i%len(discs)]
            if listas[disc]: lote_por_disc[disc].append(listas[disc].pop(0))
            i+=1
        for disc in discs: por[disc]=listas[disc]
        for disc,lote in lote_por_disc.items():
            pass # lote ja dividido no teto total
            if not lote: continue
            destino=Path(args.base)/f"dragonfly-{DISC[disc]}"/'article-inbox';print(disc,len(lote),'->',destino)
            if args.enviar:
                destino.mkdir(parents=True,exist_ok=True)
                for a in lote: (destino/f"{a['slug']}.json").write_text(json.dumps(a,ensure_ascii=False,indent=2),encoding='utf-8')
                repo=destino.parent
                for cmd in [['git','-C',str(repo),'add','article-inbox'],['git','-C',str(repo),'commit','-m',f'Dragonfly lote local {disc} {len(lote)} artigos'],['git','-C',str(repo),'push']]:
                    r=subprocess.run(cmd,capture_output=True,text=True);print(r.stdout,r.stderr)
                    if r.returncode: sys.exit('PAROU: GitHub/git avisou ou barrou. Aumente o intervalo e recalcule o MMC antes de continuar.')
        rodada+=1
        if any(por.values()):
            print(f'Aguardando {periodo} minutos ate a proxima janela desta IA...')
            time.sleep(periodo*60 if args.enviar else 0)
    print('Fim. Simulacao' if not args.enviar else 'Fim. Lotes enviados pelo caminho atual.')
# INDICE-MARCA dragonfly/program/liberar_lote_local.py#P03-main
if __name__=='__main__': main()
