#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/glm_bridge.py | TOP 31 programa velho | Auditor confere pelo TOP
# Resumo: ponte GLM antiga, pausada, nao usar nos papers.
# Partes e funcoes, linha exata:
#   ensure_dirs linha 0176
#   extract_json linha 0181
#   normalize linha 0201
#   target_root linha 0213
#   ledger_load linha 0223
#   ledger_save linha 0228
#   fix_prompt linha 0232
#   process_article linha 0239
#   _push_allowed linha 0278
#   publish_roots linha 0287
#   process_inbox linha 0338
#   build_prompt linha 0372
#   glm_api linha 0416
#   produce linha 0436
#   main linha 0465
# Entrada: mensagens GLM.
# Saida: resposta GLM.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 64 | dragonfly/program/glm_bridge.py | TOP 31 velho | estado: pausado, nao usar nos papers
# Resumo: ponte GLM antiga
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/glm_bridge.py#P01-ensure-dirs | parte ensure_dirs | linha 0176
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P02-extract-json | parte extract_json | linha 0181
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P03-normalize | parte normalize | linha 0201
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P04-target-root | parte target_root | linha 0213
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P05-ledger-load | parte ledger_load | linha 0223
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P06-ledger-save | parte ledger_save | linha 0228
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P07-fix-prompt | parte fix_prompt | linha 0232
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P08-process-article | parte process_article | linha 0239
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P09-push-allowed | parte _push_allowed | linha 0278
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P10-publish-roots | parte publish_roots | linha 0287
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P11-process-inbox | parte process_inbox | linha 0338
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P12-build-prompt | parte build_prompt | linha 0372
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P13-glm-api | parte glm_api | linha 0416
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P14-produce | parte produce | linha 0436
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P15-main | parte main | linha 0465
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/glm_bridge.py#P16-main | parte main | linha 0489
#   entrada: pedido GLM | saida: resposta GLM | quem chama: ninguem em producao
#   erro que pega: divergencia desta parte contra o esperado do TOP 31 velho, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Dragonfly GLM bridge: GLM produces, the line does everything else.

No Muse in the loop, no rework, no paid API. Two ways in, same gates:

1. FILE DROP (no API key, no limit): GLM (chat.z.ai, public account) writes
   the article JSON; the file (.json/.md/.txt, code fences OK) is saved into
   `glm-inbox/`. This bridge extracts the JSON, fills only fixed metadata
   (author/ORCID/language/published_at UTC), runs the mandatory pre-test +
   rigorous quality checker, routes approved articles to the discipline
   project's `article-inbox/` and (with --publish) runs publish_batch.py
   there: anti-repetition -> URN -> LaTeX -> PDF 10-15 pages -> publishing
   test -> site regenerated. Rejected articles go to `glm-inbox/rejected/`
   with a report + ready fix-prompt for GLM. A hash ledger makes re-dropping
   the same file a no-op (never duplicated, never reworked).

2. FREE GLM API (optional, fully hands-off): with ZAI_API_KEY in the
   environment, `--produce topics.json` calls the free GLM Flash model
   (glm-4.7-flash, $0 on api.z.ai, ~1 req/s) once per topic, feeds any
   pre-test/quality rejection back to GLM to fix itself (max 3 rounds),
   then publishes exactly as above. Without a key, --produce only writes
   ready-to-paste prompt files into `glm-inbox/prompts/` for the chat GLM.

Usage:
  python3 program/glm_bridge.py --prompt Mathematics "topic" [EM13MAT507]
  python3 program/glm_bridge.py --once [--publish] [--git-push]
  python3 program/glm_bridge.py --watch 30 --publish
  python3 program/glm_bridge.py --produce topics.json --publish
topics.json: [{"discipline":"Mathematics","topic":"...","bncc":"EM13MAT507",
               "article_type":"review"}]
Stdlib only. English only. Quality gate is never bypassed."""
import relogio  # relogio unico pasta central, nenhum relogio proprio
import argparse,datetime,hashlib,json,os,pathlib,re,shutil,subprocess,sys,time,urllib.request,urllib.error
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from common import R,CFG,PATTERN,slugify
from pre_test_article import validate,expected_sections
from quality_check import quality_report

INBOX=R/"glm-inbox"
ALIASES={"Matemática":"Mathematics","Português":"Portuguese","Inglês":"English","Química":"Chemistry",
"Física":"Physics","História":"History","Geografia":"Geography","Biologia":"Biology",
"Filosofia":"Philosophy","Sociologia":"Sociology","Literatura":"Literature",
"Conhecimentos Gerais":"General Knowledge","Informática":"Computer Science","Game":"Game"}

# INDICE-MARCA dragonfly/program/glm_bridge.py#P01-ensure-dirs
def ensure_dirs(inbox=INBOX):
    for sub in ("rejected","prompts"):
        (inbox/sub).mkdir(parents=True,exist_ok=True)

# INDICE-MARCA dragonfly/program/glm_bridge.py#P02-extract-json
def extract_json(text):
    """Accept raw JSON, ```json fences, or prose around one JSON object."""
    text=re.sub(r"```(?:json)?","",text)
    start=text.find("{")
    if start<0: raise ValueError("no JSON object found")
    depth=0; in_str=False; esc=False
    for i in range(start,len(text)):
        c=text[i]
        if in_str:
            if esc: esc=False
            elif c=="\\": esc=True
            elif c=='"': in_str=False
        elif c=='"': in_str=True
        elif c=="{": depth+=1
        elif c=="}":
            depth-=1
            if depth==0: return json.loads(text[start:i+1])
    raise ValueError("unbalanced JSON object")

# INDICE-MARCA dragonfly/program/glm_bridge.py#P03-normalize
def normalize(a):
    """Fill ONLY fixed metadata; never invent article content."""
    a=dict(a)
    a["discipline"]=ALIASES.get(a.get("discipline"),a.get("discipline"))
    a.setdefault("author",CFG.get("author","Paulo Sérgio de Andrade"))
    a.setdefault("orcid",CFG.get("author_orcid"))
    a.setdefault("language","en")
    if not a.get("published_at"):
        a["published_at"]=relogio.agora_dt().strftime("%Y-%m-%dT%H:%M:%SZ")
    return a

# INDICE-MARCA dragonfly/program/glm_bridge.py#P04-target-root
def target_root(discipline):
    """Central folder routes to the discipline project; a discipline project
    (single-discipline config) publishes into itself."""
    if len(CFG.get("disciplines",[]))==1: return R
    for p in CFG.get("projects",[]):
        if p["discipline"]==discipline and (R/"projects"/p["repository"]).exists():
            return R/"projects"/p["repository"]
    return None  # never fall back to central: a paper belongs to its discipline

# INDICE-MARCA dragonfly/program/glm_bridge.py#P05-ledger-load
def ledger_load(inbox):
    f=inbox/"ledger.json"
    try: return json.loads(f.read_text(encoding="utf-8"))
    except Exception: return {}
# INDICE-MARCA dragonfly/program/glm_bridge.py#P06-ledger-save
def ledger_save(inbox,led):
    (inbox/"ledger.json").write_text(json.dumps(led,ensure_ascii=False,indent=2),encoding="utf-8")

# INDICE-MARCA dragonfly/program/glm_bridge.py#P07-fix-prompt
def fix_prompt(errors,quality):
    return ("Fix this Dragonfly article JSON. Return ONLY the corrected complete JSON, "
            "no prose, no code fence. Problems to fix:\n- "+"\n- ".join(errors)+
            f"\nContent quality: {quality['score']}/100 (minimum 85, every criterion >=80% of its max; "
            f"weak: {', '.join(quality['weak_criteria']) or 'none'}). Keep 4,900-8,600 words, English only.")

# INDICE-MARCA dragonfly/program/glm_bridge.py#P08-process-article
def process_article(a,source_name,inbox=INBOX,publish=False,git_push=False,target_override=None):
    a=normalize(a)
    errors=validate(a); q=quality_report(a)
    if errors or not q["approved"]:
        if not errors: errors=[f"content quality {q['score']}/100 below minimum"]
        report={"file":source_name,"status":"rejected","slug":a.get("slug"),
                "errors":errors,"quality":q,"fix_prompt_for_glm":fix_prompt(errors,q)}
        (inbox/"rejected").mkdir(parents=True,exist_ok=True)
        (inbox/"rejected"/(pathlib.Path(source_name).stem+".report.json")).write_text(
            json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
        return report
    root=pathlib.Path(target_override) if target_override else target_root(a["discipline"])
    if root is None:
        report={"file":source_name,"status":"rejected","slug":a.get("slug"),
                "errors":[f"no discipline project found for {a['discipline']}; not routed to central"],
                "quality":q,"fix_prompt_for_glm":fix_prompt(["route to the discipline project"],q)}
        (inbox/"rejected").mkdir(parents=True,exist_ok=True)
        (inbox/"rejected"/(pathlib.Path(source_name).stem+".report.json")).write_text(
            json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
        return report
    dest_dir=root/"article-inbox"; dest_dir.mkdir(parents=True,exist_ok=True)
    dest=dest_dir/(a["slug"]+".json")
    _new=json.dumps(a,ensure_ascii=False,indent=2)
    if dest.exists() and dest.read_text(encoding="utf-8")!=_new:
        report={"file":source_name,"status":"rejected","slug":a.get("slug"),
                "errors":["a different article with this slug is already in the discipline inbox; not overwritten"],
                "quality":q,"fix_prompt_for_glm":fix_prompt(["use a unique slug"],q)}
        (inbox/"rejected").mkdir(parents=True,exist_ok=True)
        (inbox/"rejected"/(pathlib.Path(source_name).stem+".report.json")).write_text(
            json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
        return report
    dest.write_text(_new,encoding="utf-8")
    report={"file":source_name,"status":"approved","slug":a["slug"],"discipline":a["discipline"],
            "quality_score":q["score"],"routed_to":str(dest)}
    if publish:  # single-article path kept for direct callers; inbox/produce batch below
        publish_roots([root],git_push,[report])
    return report

# INDICE-MARCA dragonfly/program/glm_bridge.py#P09-push-allowed
def _push_allowed(root):
    """GitHub safety: >=10 min between pushes per repo (max 6/hour)."""
    stamp=(root/".git"/"dragonfly-last-push") if (root/".git").exists() else (root/".dragonfly-last-push")
    wait=int(CFG.get("publishing",{}).get("min_minutes_between_pushes",10))*60
    try: last=float(stamp.read_text().strip())
    except Exception: last=0
    return (relogio.agora_ts()-last>=wait),stamp

# INDICE-MARCA dragonfly/program/glm_bridge.py#P10-publish-roots
def publish_roots(roots,git_push=False,reports=None):
    """Publish ONCE per discipline root: up to 500 articles = 1 batch =
    1 commit/push. Never one push per article (GitHub limit safety)."""
    out={}
    for root in dict.fromkeys(str(r) for r in roots):
        root=pathlib.Path(root)
        r=subprocess.run([sys.executable,str(PATTERN/"program/publish_batch.py")],cwd=root,capture_output=True,text=True,env={**os.environ,"DRAGONFLY_ROOT":str(root)})
        try: rep=json.loads((root/"latest-report.json").read_text(encoding="utf-8"))
        except Exception: rep={"approved":[],"stdout":r.stdout[-2000:],"stderr":r.stderr[-2000:]}
        info={"publish_returncode":r.returncode,"publish_report":rep}
        approved={x.get("slug") for x in rep.get("approved",[])}
        if git_push and approved and r.returncode!=0:
            # Fail loud (triple check v43): publish_batch writes the
            # report (approved included) BEFORE exiting nonzero on a
            # showcase failure (v42). Committing here would push the
            # stale listing and call it published, undoing v42.
            info["git_push"]="aborted_publish_failed"
            info["publish_error"]=((r.stderr or "")+(r.stdout or ""))[-500:]
        elif git_push and approved and (root/".git").exists():
            allowed,stamp=_push_allowed(root)
            if not allowed:
                info["git_push"]="deferred_min_10min_between_pushes_max_6_per_hour"
            else:
                _add=subprocess.run(["git","add","-A"],cwd=root,capture_output=True,text=True)
                _com=subprocess.run(["git","commit","-m",f"Dragonfly: batch of {len(approved)} article(s)"],cwd=root,capture_output=True,text=True)
                info["git_add_returncode"]=_add.returncode; info["git_commit_returncode"]=_com.returncode
                if _add.returncode!=0 or _com.returncode!=0:
                    # Fail loud (triple check v42): unchecked add/commit let
                    # a push of nothing look like a published batch.
                    info["git_push"]="aborted_add_or_commit_failed"
                    info["git_error"]=((_add.stderr or "")+(_com.stderr or "")+(_com.stdout or ""))[-500:]
                    g=None
                else:
                    g=subprocess.run(["git","push"],cwd=root,capture_output=True,text=True)
                if g is not None:
                    info["git_push_returncode"]=g.returncode
                    if g.returncode==0:
                        try: stamp.write_text(str(relogio.agora_ts()))
                        except Exception as ex: info["git_stamp_error"]=str(ex)[:200]
        out[str(root)]=info
        for report in (reports or []):
            dest=report.get("routed_to","")
            if dest and str(pathlib.Path(dest).parent.parent)==str(root):
                report.update(info)
                # "published" only when publish succeeded and, if a push
                # was requested, the push actually succeeded (v43).
                _live=r.returncode==0 and (not git_push or info.get("git_push_returncode")==0)
                report["status"]="published" if report.get("slug") in approved and _live else "approved_not_published"
    return out

# INDICE-MARCA dragonfly/program/glm_bridge.py#P11-process-inbox
def process_inbox(inbox=INBOX,publish=False,git_push=False,target_override=None):
    ensure_dirs(inbox); led=ledger_load(inbox); results=[]
    for f in sorted(inbox.iterdir()):
        if not f.is_file() or f.suffix.lower() not in (".json",".md",".txt") or f.name=="ledger.json":
            continue
        raw=f.read_bytes(); h=hashlib.sha256(raw).hexdigest()
        if h in led:
            f.unlink()  # slim: duplicate copy deleted, ledger is the proof
            results.append({"file":f.name,"status":"duplicate_skipped","slug":led[h].get("slug")}); continue
        try:
            a=extract_json(raw.decode("utf-8",errors="replace"))
            rep=process_article(a,f.name,inbox,False,False,target_override)  # publish once per root below (500/batch, 1 push)
        except Exception as ex:
            rep={"file":f.name,"status":"rejected","errors":["unreadable article: "+str(ex)[:300]]}
            (inbox/"rejected"/(f.stem+".report.json")).write_text(
                json.dumps(rep,ensure_ascii=False,indent=2),encoding="utf-8")
        if rep["status"]=="rejected":
            shutil.move(str(f),inbox/"rejected"/f.name)  # kept only to fix
        else:
            f.unlink()  # slim: approved JSON not kept as a processed copy;
            # archive is LaTeX+PDF+page, anti-repetition lives in registry
        led[h]={"slug":rep.get("slug"),"status":rep["status"],
                "at":relogio.agora_dt().isoformat()}
        results.append(rep)
    if publish:
        roots=[pathlib.Path(r["routed_to"]).parent.parent for r in results if r.get("routed_to")]
        if roots: publish_roots(roots,git_push,results)
        _final={r.get("slug"):r.get("status") for r in results if r.get("slug")}
        for _h,_e in led.items():  # ledger reflects final published status
            if _e.get("slug") in _final: _e["status"]=_final[_e["slug"]]
    ledger_save(inbox,led)
    return results

# INDICE-MARCA dragonfly/program/glm_bridge.py#P12-build-prompt
def build_prompt(discipline,topic,bncc="",article_type="review"):
    discipline=ALIASES.get(discipline,discipline)
    secs=" > ".join(expected_sections(article_type))
    try:
        reg=json.loads((R/"theoretical-base-sources.json").read_text(encoding="utf-8"))
        bases=", ".join(reg.get("discipline_bases",{}).get(discipline,[]))
    except Exception: bases=""
    return f"""Write ONE complete Dragonfly scientific article as a single JSON object.
Return ONLY the JSON. No prose, no markdown, no code fence.

Topic: {topic}
Discipline: {discipline} (exactly this English name)
Article type: {article_type}
BNCC code: {bncc or "(omit the bncc field)"}

Hard rules (automatic pre-test + quality checker reject anything else):
- English only. 4,900-8,600 words total (10-15 pages). No repeated sentence/paragraph.
- Fields: slug (lowercase-hyphens, 8-100 chars), title (30-160 chars), abstract
  (150-250 words stating objective, method/approach, result/finding, conclusion),
  discipline, author "Paulo Sérgio de Andrade", orcid "{CFG.get('author_orcid')}",
  language "en", article_type "{article_type}", published_at (current UTC, e.g.
  "2026-12-20T22:05:00Z"), keywords (3-6, unique), sections, declarations, references.
- The author name must NOT appear in title/abstract/keywords/sections.
- sections: exactly 5, in this order: {secs}. Each at least 120 words, deep and
  specific (definitions, evidence, examples, limits), sentences under 35 words on average.
- references: at least 5, each with authors/year/title/source and DOI or clean URL;
  at least 3 from recognized scientific sources ({bases}; BNCC/MEC never counts),
  at least 2 distinct such sources, Theoretical Background citing at least 2 distinct
  recognized sources. Cite every reference as [n] in first-citation order; every
  section except Conclusion cites at least one reference. Real references only.
- declarations: ethics, funding, conflict_of_interest, data_availability,
  author_contributions, license (must contain "CC BY 4.0").
- figures/tables only with caption+source; equations as LaTeX strings. No placeholder/TODO.
- You are judged like a congress/rigorous-journal board (peer_review criterion,
  quality >=85/100, every criterion >=80%): state a clear problem/question/gap
  in the Introduction; state your contribution/originality explicitly; make the
  method transparent and replicable (steps, criteria, selection, sources, data,
  analysis); prove results with citations, numbers and/or figure/table/equation;
  make the conclusion clearly follow the results; use current and relevant
  literature (at least 2 references from the last 10 years, classics allowed
  besides); write clearly; title and abstract must match the content; citations
  precise (every [n] points to a real, non-duplicated reference, no future dates)."""

# INDICE-MARCA dragonfly/program/glm_bridge.py#P13-glm-api
def glm_api(prompt):
    """Free GLM Flash via api.z.ai (OpenAI-compatible). Key from env only."""
    key=os.environ.get("ZAI_API_KEY") or os.environ.get("GLM_API_KEY")
    if not key: return None
    body=json.dumps({"model":os.environ.get("GLM_MODEL","glm-4.7-flash"),
        "messages":[{"role":"user","content":prompt}],"temperature":0.7,
        "max_tokens":16000}).encode()
    for attempt in range(4):
        req=urllib.request.Request("https://api.z.ai/api/paas/v4/chat/completions",data=body,
            headers={"Content-Type":"application/json","Authorization":"Bearer "+key})
        try:
            with urllib.request.urlopen(req,timeout=600) as resp:
                data=json.loads(resp.read())
            return data["choices"][0]["message"]["content"]
        except urllib.error.HTTPError as ex:
            if ex.code==429 and attempt<3: time.sleep(5*(attempt+1)); continue
            raise
    return None

# INDICE-MARCA dragonfly/program/glm_bridge.py#P14-produce
def produce(topics,inbox=INBOX,publish=False,git_push=False):
    ensure_dirs(inbox); results=[]
    for t in topics:
        prompt=build_prompt(t["discipline"],t["topic"],t.get("bncc",""),t.get("article_type","review"))
        text=glm_api(prompt)
        if text is None:  # no key: hand the prompt to the chat GLM, zero cost
            name=slugify(t["topic"])[:60]+".prompt.txt"
            (inbox/"prompts"/name).write_text(prompt,encoding="utf-8")
            results.append({"topic":t["topic"],"status":"prompt_written_no_api_key","prompt":name}); continue
        for round_no in range(1,4):  # GLM fixes its own rejection, no Muse
            try: a=normalize(extract_json(text))
            except Exception as ex:
                text=glm_api("Return ONLY one valid JSON object, no prose. Error: "+str(ex)+"\n"+prompt); continue
            errors=validate(a); q=quality_report(a)
            if not errors and q["approved"]: break
            if round_no<3:
                text=glm_api(fix_prompt(errors,q)+"\n\nCurrent JSON:\n"+json.dumps(a,ensure_ascii=False))
        else:
            a=None
        if a is None:
            results.append({"topic":t["topic"],"status":"rejected_after_3_rounds"}); continue
        results.append(process_article(a,a["slug"]+".json",inbox,False,False))
        time.sleep(1.1)  # free tier ~1 req/s
    if publish:
        roots=[pathlib.Path(r["routed_to"]).parent.parent for r in results if r.get("routed_to")]
        if roots: publish_roots(roots,git_push,results)
    return results

# INDICE-MARCA dragonfly/program/glm_bridge.py#P15-main
def main():
    ap=argparse.ArgumentParser(description="Dragonfly GLM bridge (no Muse, no paid API)")
    ap.add_argument("--once",action="store_true",help="process glm-inbox/ once")
    ap.add_argument("--watch",type=int,metavar="SECONDS",help="keep processing glm-inbox/ every N seconds")
    ap.add_argument("--produce",metavar="TOPICS_JSON",help="GLM writes articles for these topics")
    ap.add_argument("--prompt",nargs="+",metavar="ARG",help='print GLM prompt: DISCIPLINE "topic" [BNCC]')
    ap.add_argument("--publish",action="store_true",help="run publish_batch.py after approval")
    ap.add_argument("--git-push",action="store_true",help="commit+push after publishing (site updates itself)")
    ap.add_argument("--inbox",default=str(INBOX))
    args=ap.parse_args(); inbox=pathlib.Path(args.inbox)
    if args.prompt:
        print(build_prompt(args.prompt[0],args.prompt[1] if len(args.prompt)>1 else "",
                           args.prompt[2] if len(args.prompt)>2 else "")); return
    if args.produce:
        topics=json.loads(pathlib.Path(args.produce).read_text(encoding="utf-8"))
        print(json.dumps(produce(topics,inbox,args.publish,args.git_push),ensure_ascii=False,indent=2)); return
    if args.watch:
        print(f"GLM bridge watching {inbox} every {args.watch}s (Ctrl+C stops)",flush=True)
        while True:
            for r in process_inbox(inbox,args.publish,args.git_push):
                print(json.dumps(r,ensure_ascii=False),flush=True)
            time.sleep(max(5,args.watch))
    print(json.dumps(process_inbox(inbox,args.publish,args.git_push),ensure_ascii=False,indent=2))
# INDICE-MARCA dragonfly/program/glm_bridge.py#P16-main
if __name__=="__main__": main()
