#!/usr/bin/env python3
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 15:52 America/Sao_Paulo)
# AUX 120 | dragonfly/program/relogio.py | relogio unico todo projeto | estado: usado
# Resumo: unico relogio do projeto, Cloudflare principal timeapi.io reserva, divergencia alerta
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/relogio.py#P01-agora | parte agora | entrada: fonte internet | saida: timestamp fonte divergencia | quem chama: todo programa pagina workflow que precisa data hora
#   erro que pega: cron GitHub nao disparar, relogio maquina ou navegador errado, divergencia de fonte
#   teste: bom fontes batem passa, ruim divergencia grande alerta, principal caindo usa reserva
#   dependencia: Cloudflare trace e timeapi.io | proibicao: nao chamar Cloudflare Worker vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, cron GitHub continua reserva, producao sem parar
# INDICE-MARCA dragonfly/program/relogio.py#P02-vigia | parte vigia | entrada: generated_at fila diagnostico | saida: disparar sim nao | quem chama: vigia central 1 minuto
# INDICE-MARCA dragonfly/program/relogio.py#P03-formatar-vencendo | parte formatar vencendo | entrada: timestamp prazo | saida: PT EN bissexto vencendo | quem chama: agenda lixeira reset retry quarentena expiracao certificado
# INDICE-MARCAS-FIM
"""Relogio unico Dragonfly (Paulo/central 2026-12-27). Todo projeto chama este,
nenhum relogio proprio. Fonte principal renomada: Cloudflare (ts do trace).
Reserva renomada: timeapi.io. Compara as duas; divergencia >120s = alerta,
nao disparar geracao. Sem chave/token. Uso: relogio.py [--atraso-de ISO]
[--vigia] devolve JSON: data, greenwich, brasil, dia_semana, fuso,
timestamp, atraso_s, proxima_rodada, fonte, alerta_divergencia. AUX 120, indice comanda AUX 121."""
import json,sys,time,urllib.request
from datetime import datetime,timezone,timedelta
from zoneinfo import ZoneInfo
DIAS=["segunda-feira","terca-feira","quarta-feira","quinta-feira","sexta-feira","sabado","domingo"]
def _get(u):
 req=urllib.request.Request(u,headers={"User-Agent":"dragonfly-relogio"})
 with urllib.request.urlopen(req,timeout=10) as r: return r.read().decode()
def fonte_principal():
 for line in _get("https://www.cloudflare.com/cdn-cgi/trace").splitlines():
  if line.startswith("ts="): return float(line[3:])
 raise ValueError("sem ts")
def fonte_reserva():
 d=json.loads(_get("https://timeapi.io/api/time/current/zone?timeZone=UTC"))
 return datetime.fromisoformat(d["dateTime"]).replace(tzinfo=timezone.utc).timestamp()
_cache=[0,None]
def agora():
 if _cache[1] and time.monotonic()-_cache[0]<60: return _cache[1]
 r=_agora_sem_cache(); _cache[0]=time.monotonic(); _cache[1]=r; return r
def _agora_sem_cache():
 fonte="cloudflare"; alerta=False; div=None
 try: ts=fonte_principal()
 except Exception:
  ts=fonte_reserva(); fonte="timeapi.io(reserva)"
 else:
  try:
   div=abs(ts-fonte_reserva()); alerta=div>120
  except Exception: pass
 return ts,fonte,alerta,div
def relogio(atraso_de=None):
 ts,fonte,alerta,div=agora()
 utc=datetime.fromtimestamp(ts,timezone.utc); br=utc.astimezone(ZoneInfo("America/Sao_Paulo"))
 atraso=None; prox=None
 if atraso_de:
  ger=datetime.strptime(atraso_de,"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
  atraso=int((utc-ger).total_seconds()); prox=(ger+timedelta(seconds=600)).strftime("%Y-%m-%dT%H:%M:%SZ")
 return {"data":br.strftime("%Y-%m-%d"),"greenwich":utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
  "brasil":br.strftime("%Y-%m-%dT%H:%M:%S-03:00"),"dia_semana":DIAS[br.weekday()],
  "fuso":"America/Sao_Paulo (UTC-3)","timestamp":int(ts),"atraso_s":atraso,
  "proxima_rodada":prox,"fonte":fonte,"divergencia_s":None if div is None else round(div,1),
  "alerta_divergencia":alerta}
def vigia():
 # compara fila/diagnostico publicos; passou 10min -> disparar os dois
 out={}
 for nome in ("fila","diagnostico"):
  d=json.loads(_get(f"https://andradepsa.github.io/fly/{nome}.json"))
  out[nome]=relogio(d["generated_at"]); out[nome]["generated_at"]=d["generated_at"]
 disparar=any(v["atraso_s"]>600 for v in out.values()) and not any(v["alerta_divergencia"] for v in out.values())
 return {"disparar":disparar,"alerta_divergencia":any(v["alerta_divergencia"] for v in out.values()),"fila":out["fila"],"diagnostico":out["diagnostico"]}
if __name__=="__main__":
 if "--vigia" in sys.argv: print(json.dumps(vigia(),ensure_ascii=False))
 elif "--atraso-de" in sys.argv: print(json.dumps(relogio(sys.argv[sys.argv.index("--atraso-de")+1]),ensure_ascii=False))
 else: print(json.dumps(relogio(),ensure_ascii=False))

# Dependentes (data paper/stats/latest/cache/janela/backup/auditoria/agenda/
# lixeira/reset/retry/sitemap/feed/OAI/BibTeX/logs/quarentena/virada mes-ano/
# bissexto/fuso visitante/PT-EN/expiracao): todos chamam relogio()/agora()
# daqui, nenhum relogio proprio. Helpers:
import calendar as _cal
def formatar(ts):
 utc=datetime.fromtimestamp(ts,timezone.utc); br=utc.astimezone(ZoneInfo("America/Sao_Paulo"))
 return {"ano":br.year,"mes":br.month,"bissexto":_cal.isleap(br.year),
  "formato_pt":br.strftime("%d/%m/%Y %H:%M:%S"),"formato_en":utc.strftime("%Y-%m-%d %H:%M:%S UTC"),
  "greenwich":utc.strftime("%Y-%m-%dT%H:%M:%SZ"),"dia_semana":DIAS[br.weekday()]}
def vencendo(prazo_iso,dias_alerta=7):
 ts,fonte,alerta,div=agora()
 prazo=datetime.strptime(prazo_iso,"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()
 return {"prazo":prazo_iso,"restam_s":int(prazo-ts),"vencendo":prazo-ts<=dias_alerta*86400,
  "vencido":prazo<ts,"fonte":fonte,"alerta_divergencia":alerta}

def agora_ts():
 return agora()[0]
def agora_dt(tz=timezone.utc):
 return datetime.fromtimestamp(agora()[0],timezone.utc).astimezone(tz)
