#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/quality_check.py | TOP 17 qualidade | Auditor confere pelo TOP
# Resumo: verificador de qualidade, referencia, tema e molde.
# Partes e funcoes, linha exata:
#   quality_report linha 0378
#   correction_block linha 0779
#   format_report linha 0806
# Entrada: article.json.
# Saida: aprovado ou barrado com motivo.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 72 | dragonfly/program/quality_check.py | TOP 17 | estado: usado
# Resumo: qualidade, referencia, tema e molde
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/quality_check.py#P01-quality-report | parte quality_report | linha 0378
#   entrada: paper JSON | saida: nota e erros | quem chama: pre_test_article
#   erro que pega: divergencia desta parte contra o esperado do TOP 17, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P02-correction-block | parte correction_block | linha 0779
#   entrada: paper JSON | saida: nota e erros | quem chama: pre_test_article
#   erro que pega: divergencia desta parte contra o esperado do TOP 17, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P03-format-report | parte format_report | linha 0806
#   entrada: paper JSON | saida: nota e erros | quem chama: pre_test_article
#   erro que pega: divergencia desta parte contra o esperado do TOP 17, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P04-main | parte main | linha 0824
#   entrada: paper JSON | saida: nota e erros | quem chama: pre_test_article
#   erro que pega: divergencia desta parte contra o esperado do TOP 17, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P05-reference-topic-counts | parte reference_topic_counts | linha 0236
#   entrada: paper JSON | saida: contagem tema sinonimo sigla base generica | quem chama: quality_report TOP 17 e TOP 18
#   erro que pega: referencia generica repetida sem relacao, sem alarme falso de base sinonimo e sigla
#   teste: bom passa ruim barra e amostra real recontada, nada excluir em massa
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P06-writing-score | parte writing_score | linha 0306
#   entrada: paper JSON | saida: nota escrita 0-100 faixa penalidades contagens, separada das referencias | quem chama: quality_report TOP 17
#   erro que pega: frase sem sentido, gramatica quebrada, repeticao molde, deriva, vagueza, estrutura
#   teste: --teste-escrita bom passa ruim barra; todos 24142 pontuados 2026-12-27
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P07-stem-words | parte _stem_words | linha 0227
#   entrada: dados da parte _stem_words | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P08-initials | parte _initials | linha 0231
#   entrada: dados da parte _initials | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P09-w-words | parte _w_words | linha 0300
#   entrada: dados da parte _w_words | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P10-w-content | parte _w_content | linha 0302
#   entrada: dados da parte _w_content | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P11-w-sentences | parte _w_sentences | linha 0304
#   entrada: dados da parte _w_sentences | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/quality_check.py#P12-writing-teste | parte _writing_teste | linha 0359
#   entrada: dados da parte _writing_teste | saida: resultado da parte | quem chama: programa dono e Auditor do TOP 35
#   erro que pega: divergencia desta parte contra o esperado do TOP 35, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Dragonfly content-quality checker (separate program).

Objective score 0-100 with a per-criterion report. Fully local and
automatic: no API, no external service, no rate limit. Rigorous gate:
total >= MIN_SCORE (85) AND every criterion >= 80% of its maximum AND no
hard failure - any weak criterion bars the article, however high the
total. Enforced by the pre-test and again by the publishing test.

Criteria (100): structure 10, depth 15, references 20 (grounded, current,
precisely cited), coherence (title-abstract-conclusion) 15, peer_review 10
(the congress/journal board criteria: clear problem, stated contribution,
transparent replicable method, proven results, conclusion following the
results), repetition 10, readability 10, originality 10.
Honest limit: a program checks verifiable proxies (explicit problem and
contribution statements, method detail, cited/numeric evidence, vocabulary
overlap, reference currency/accuracy); it cannot judge true novelty or
scientific correctness like a human reviewer.

Usage: python3 program/quality_check.py article.json [--json]
Exit 0 = approved (>= MIN_SCORE), 1 = barred.
"""
import json, sys, re, collections
from common import (CFG, word_count, norm, sentences as _sentences,
                    shingles as _shingles, sim as _sim,
                    cited_numbers as _cited, expected_sections as _expected,
                    recognized_source as _recognized)

try:
    from barreiras_loteB import verificar as _barreira_loteB
except Exception:
    _barreira_loteB = None

MIN_SCORE = CFG.get("quality_min_score", 85)
CRITERION_MIN = CFG.get("quality_criterion_min_fraction", 0.8)
STOP = set("the a an and or of to in for on with as by is are be this that from it its at".split())


# Referencia no tema (Paulo 2026-12-27, ajuste apos amostra de 42):
# conta tema, sinonimo, sigla e base da disciplina ate 2; generica
# repetida conhecida sem casamento nao conta e, em metade ou mais
# das referencias, barra. Nada excluir em massa por esta regra.
_GENERIC_WORDS = set("study studies research analysis review evidence theory theoretical background education learning teaching school student students science scientific journal article paper approach method methods model models framework system systems development history historical social society culture cultural general introduction using based toward towards through between within among".split())
_SYNONYM_GROUPS = [
    "whistle edgetone aeroacoustic aeroacoustics kettle steam",
    "biography life memoir",
    "flood inundation flooding",
    "heat thermal temperature heating",
    "student pupil learner",
    "teacher educator instructor",
    "child children kid kids childhood",
    "insurance insured insurer",
    "slide playground slippery friction",
    "power statistical significance",
    "forest deforestation woodland",
    "river stream watershed basin",
    "soil erosion sediment",
    "climate rainfall precipitation drought",
    "disease illness infection pathogen virus bacteria",
    "cell cellular molecular gene genetic dna rna protein",
    "energy electricity electric voltage current",
    "gravity gravitational orbit orbital planet",
    "language linguistic grammar vocabulary reading writing",
    "poem poetry poet verse novel fiction narrative",
    "war battle military conflict soldier",
    "city urban municipality town",
    "farm farming agriculture agricultural crop harvest",
    "market trade commerce economic economy price",
    "game games gameplay player players board video",
    "music musical song melody rhythm",
    "art artistic painting drawing aesthetic aesthetics beauty",
    "ethics ethical moral morality metaphysics epistemology",
    "community communities inequality stratification",
    "landscape territory region regional cartography",
    "chemical reaction molecule compound synthesis",
    "mechanics quantum relativity thermodynamics optics electromagnetism",
    "algebra geometry calculus arithmetic probability statistics",
    "algorithm algorithms software database programming",
    "health healthy nutrition diet obesity",
    "water aquatic river lake ocean marine",
    "animal animals species wildlife fauna",
    "plant plants vegetation flora seed seeds",
    "law legal rights justice court",
    "religion religious sacred church faith",
    "memory memories remembering forgetting",
    "digital online internet virtual algorithmic",
    "work worker workers labour labor employment job jobs",
    "food eating meal meals cooking recipe",
    "book books reading library libraries author authors",
    "woman women female gender feminist",
    "black afro african racism racial",
    "indigenous native aboriginal peoples",
    "migration migrant migrants immigrant immigration refugee",
    "violence violent abuse aggression",
    "democracy democratic election elections voting vote",
]
_ACRONYMS = {"dna": "deoxyribonucleic acid", "rna": "ribonucleic acid",
             "lsm": "log structured merge", "bncc": "base nacional comum curricular",
             "enem": "exame nacional ensino medio", "pisa": "programme international student assessment",
             "ai": "artificial intelligence", "ia": "inteligencia artificial",
             "gps": "global positioning system", "cpu": "central processing unit",
             "sql": "structured query language", "api": "application programming interface",
             "doi": "digital object identifier", "isbn": "international standard book number",
             "issn": "international standard serial number", "who": "world health organization",
             "unesco": "united nations educational scientific cultural organization",
             "ibge": "instituto brasileiro geografia estatistica",
             "mec": "ministerio educacao", "usp": "universidade sao paulo"}
_BASE_BY_DISCIPLINE = {
    "biology": ["molecular biology of the cell", "campbell biology", "biology campbell", "principles of biology"],
    "physics": ["fundamentals of physics", "university physics", "physics for scientists and engineers", "conceptual physics"],
    "chemistry": ["atkins physical chemistry", "physical chemistry", "organic chemistry", "general chemistry", "principles of modern chemistry"],
    "computer science": ["introduction to algorithms", "computer networks", "operating system concepts", "database system concepts", "artificial intelligence a modern approach", "computer organization and design"],
    "mathematics": ["calculus early transcendentals", "linear algebra done right", "principles of mathematical analysis", "introduction to probability", "discrete mathematics and its applications"],
    "english": ["english grammar in use", "how languages are learned", "second language acquisition", "teaching english as a foreign language"],
    "portuguese": ["gramatica normativa da lingua portuguesa", "linguistica textual", "generos textuais", "letramento"],
    "history": ["a peoples history", "historia do brasil", "the making of the english working class", "apologia da historia"],
    "geography": ["geografia critica", "por uma outra globalizacao", "physical geography", "human geography"],
    "philosophy": ["critique of pure reason", "critica da razao pura", "meditations on first philosophy", "a theory of justice", "nicomachean ethics"],
    "sociology": ["the sociological imagination", "economy and society", "the rules of sociological method", "distinction a social critique"],
    "literature": ["theory of literature", "anatomy of criticism", "oral literature in africa", "the hero with a thousand faces"],
    "general knowledge": ["sapiens a brief history of humankind", "a brief history of time", "thinking fast and slow"],
    "game": ["rules of play", "game design workshop", "the art of game design", "homo ludens"],
}
_GENERIC_REPEATED = [
    "molecular biology of the cell", "campbell biology", "fundamentals of physics",
    "introduction to algorithms", "atkins physical chemistry", "university physics",
    "organic chemistry", "sapiens a brief history of humankind", "thinking fast and slow",
    "a brief history of time", "introduction to psychology", "principles of economics",
    "research methods in education", "educational research", "how to write a thesis",
]

# INDICE-MARCA dragonfly/program/quality_check.py#P07-stem-words
def _stem_words(t):
    return {w[:6] for w in norm(t) if len(w) >= 4 and w not in STOP and w not in _GENERIC_WORDS}

# INDICE-MARCA dragonfly/program/quality_check.py#P08-initials
def _initials(t):
    skip = {"the", "of", "and", "a", "an", "de", "do", "da", "e", "in", "on", "for", "to"}
    return "".join(w[0] for w in norm(t) if w not in skip)

# INDICE-MARCA dragonfly/program/quality_check.py#P05-reference-topic-counts
def reference_topic_counts(a):
    """Conta referencias no tema: tema, sinonimo, sigla, base ate 2,
    generica repetida sem casamento. Retorna dict com indices 1-based."""
    refs = a.get("references", []) if isinstance(a.get("references"), list) else []
    kw = a.get("keywords", []) if isinstance(a.get("keywords"), list) else []
    topic_text = str(a.get("title", "")) + " " + " ".join(k for k in kw if isinstance(k, str))
    topic = _stem_words(topic_text)
    # sinonimos: grupo que toca o tema entra inteiro no conjunto
    syn = set()
    for group in _SYNONYM_GROUPS:
        stems = {w[:6] for w in group.split() if len(w) >= 4}
        if stems & topic:
            syn |= stems
    # siglas do paper e nome por extenso conhecido
    acronyms = {w.lower() for w in re.findall(r"\b[A-Z]{2,}\b", topic_text)}
    acronyms |= {w for w in norm(topic_text) if w in _ACRONYMS}
    expanded = set()
    for ac in acronyms:
        if ac in _ACRONYMS:
            expanded |= _stem_words(_ACRONYMS[ac])
    discipline = " ".join(norm(a.get("discipline", "")))
    base_titles = _BASE_BY_DISCIPLINE.get(discipline, [])
    by_topic, by_synonym, by_base, generic = [], [], [], []
    for i, r in enumerate(refs, 1):
        if not isinstance(r, dict):
            continue
        title = str(r.get("title", ""))
        title_norm = " ".join(norm(title))
        stems = _stem_words(title)
        authors = _stem_words(str(r.get("authors", "")))
        is_generic = any(g in title_norm for g in _GENERIC_REPEATED)
        if stems & topic or authors & topic:
            by_topic.append(i)
        elif any(b in title_norm for b in base_titles):
            if len(by_base) < 2:
                by_base.append(i)
            elif is_generic:
                generic.append(i)
        elif stems & (syn | expanded) or _initials(title) in acronyms or                 any(ac in norm(title) and ac in _ACRONYMS for ac in acronyms) or                 any(w in _ACRONYMS and _stem_words(_ACRONYMS[w]) & topic
                    for w in norm(title)):
            by_synonym.append(i)
        elif is_generic:
            generic.append(i)
    counted = sorted(set(by_topic + by_synonym + by_base))
    return {"counted": counted, "by_topic": by_topic,
            "by_synonym_or_acronym": by_synonym, "by_base": by_base,
            "generic_repeated": generic,
            "offtopic": [i for i in range(1, len(refs) + 1) if i not in counted],
            "topic_words": topic}


# Nota de escrita separada das referencias (Paulo 2026-12-27 17:15).
# Documento recursivo primeiro, codigo depois, amostra 70, todos
# 24.142 pontuados: boa 16.249, mista 7.819, ruim 74. Faixas boa
# 75-100, mista 55-74, ruim 0-54. Nota separada: nao mistura com
# referencia, nao exclui publicado sozinha; no portao de paper novo
# faixa ruim volta para correcao com motivo. Deterministico, sem rede.
_W_STOP=set("the a an and or of to in for on with as by is are be been being this that these those it its from at into over under between within without about after before during each other more most such than then when where which who whom what how why can could should would may might must not no yes also however therefore thus hence one two first second".split())
_W_LEGIT={"had","that","is","was","very","long","ha","no","so"}
_W_NONSENSE=re.compile(r"\((?:while|where|alongside|see also|with)\b[^)]{0,140}?\b(?:logged|recorded|monitored|checks?|alongside)\b[^)]*\)|\([^)]{0,140}?\b(?:were|was) (?:logged|recorded|monitored)\b[^)]*\)",re.I)
_W_BROKEN=[re.compile(x,re.I) for x in [r"\bthe the\b",r"\bis a during\b",r"\b(?:is|are|was|were) a (?:during|between|within|without|under|over)\b",r"\(\s*\)",r"\s[,.;:!?]{2,}"]]
_W_MOLD=["the objective is to explain","this article asks what","rather than inferred from a proxy","subject to the stated boundary conditions","numbers alone cannot settle it","in conclusion, this article has shown","further research is needed","plays a crucial role","in today's world","it is important to note","separates explanation from mere description","hiding in plain sight","evidence can settle","rather than an excuse for vague","where rival accounts begin to strain","the shift itself becomes data","a pattern hiding","for the careful reader","stage by stage","in the laboratory notebook"]
_W_WORD=re.compile(r"[a-z][a-z'-]{1,}")
# INDICE-MARCA dragonfly/program/quality_check.py#P09-w-words
def _w_words(t): return _W_WORD.findall(str(t).lower())
# INDICE-MARCA dragonfly/program/quality_check.py#P10-w-content
def _w_content(t): return {w for w in _w_words(t) if len(w)>3 and w not in _W_STOP}
# INDICE-MARCA dragonfly/program/quality_check.py#P11-w-sentences
def _w_sentences(t): return [x.strip() for x in re.split(r"(?<=[.!?])\s+",str(t)) if len(x.strip())>20]
# INDICE-MARCA dragonfly/program/quality_check.py#P06-writing-score
def writing_score(a):
    """Nota de escrita 0-100 separada das referencias."""
    if not isinstance(a,dict): a={}
    title=str(a.get("title","") or ""); abstract=str(a.get("abstract","") or "")
    secs=[s for s in a.get("sections",[]) if isinstance(s,dict)] if isinstance(a.get("sections"),list) else []
    body="\n".join(str(s.get("text","") or "") for s in secs)
    text=abstract+"\n"+body; ws=_w_words(text); n=max(len(ws),1); per1000=1000.0/n
    pen={}; counts={}
    c=len(_W_NONSENSE.findall(text)); counts["frase_sem_sentido"]=c; dens=c*per1000
    pen["frase_sem_sentido"]=min(45.0,dens*18.0) if c>=3 else min(6.0,dens*6.0)
    broken=sum(len(x.findall(text)) for x in _W_BROKEN)
    rep=sum(1 for x,y in zip(ws,ws[1:]) if x==y and x not in _W_LEGIT)
    holes=len(re.findall(r"[a-z]  +[a-z]",text.lower()))
    counts.update(gramatica_quebrada=broken,palavra_repetida=rep,buraco_espaco_duplo=holes)
    pen["gramatica"]=min(20.0,(broken*2.0+max(0,rep-2)*0.7+holes*1.5)*max(per1000,0.15))
    sh=[tuple(ws[i:i+8]) for i in range(max(0,len(ws)-7))]
    dup_sh=sum(v-1 for v in collections.Counter(sh).values() if v>1)
    sents=_w_sentences(body)
    dup_sent=sum(v-1 for v in collections.Counter(x.lower() for x in sents).values() if v>1)
    mold=sum(text.lower().count(m) for m in _W_MOLD)
    counts.update(shingle_repetido=dup_sh,frase_duplicada=dup_sent,molde=mold)
    pen["repeticao_molde"]=min(35.0,dup_sh*per1000*0.45+dup_sent*2.0+mold*1.2)
    avg_len=n/max(1,len(_w_sentences(text))); counts["palavras_por_frase"]=round(avg_len,1)
    pen["frase_longa"]=min(10.0,max(0.0,avg_len-28.0)*0.8)
    kw=a.get("keywords") if isinstance(a.get("keywords"),list) else []
    core=_w_content(title+" "+" ".join(k for k in kw if isinstance(k,str))+" "+abstract)
    def drift(ss):
        if not ss or not core: return 0.0
        return sum(1 for sent in ss if not ({t.strip(".,;:!?()[]\"") for t in sent.lower().split()} & core))/len(ss)
    sec_sents=[_w_sentences(s.get("text","") or "") for s in secs]
    all_sents=[x for ss in sec_sents for x in ss]
    d_all=drift(all_sents); d_worst=max([drift(ss) for ss in sec_sents] or [0.0])
    counts.update(deriva_corpo=round(d_all,3),deriva_pior_secao=round(d_worst,3))
    pen["deriva"]=min(20.0,max(0.0,d_all-0.35)*28.0+max(0.0,d_worst-0.65)*12.0)
    nums=len(re.findall(r"\d+(?:[.,]\d+)?",body)); cites=len(re.findall(r"\[\d+\]",body))
    spec=(nums+cites*2)*per1000
    counts.update(numeros=nums,citacoes=cites,especificidade_por_mil=round(spec,2))
    pen["vagueza"]=min(10.0,max(0.0,4.0-spec)*1.6)
    struct=0.0
    if len(secs)<4: struct+=4.0
    aw=len(_w_words(abstract))
    if aw<80 or aw>350: struct+=2.0
    concl=str(secs[-1].get("text","") or "") if secs else ""
    if concl and abstract:
        ov=len(_w_content(concl)&_w_content(abstract))/max(1,len(_w_content(abstract)))
        counts["conclusao_sobreposicao_resumo"]=round(ov,3)
        if ov<0.08: struct+=4.0
    counts.update(secoes=len(secs),palavras_resumo=aw,palavras_total=n)
    pen["estrutura"]=min(10.0,struct)
    total=max(0.0,100.0-sum(pen.values()))
    return {"nota":round(total,1),"faixa":"boa" if total>=75 else "mista" if total>=55 else "ruim",
            "penalidades":{k:round(v,1) for k,v in pen.items() if v>0.05},"contagens":counts}
# INDICE-MARCA dragonfly/program/quality_check.py#P12-writing-teste
def _writing_teste():
    import random, copy
    rng=random.Random(42); vocab=["w"+chr(97+i//26)+chr(97+i%26)+"x" for i in range(400)]; secs=[]
    for t in ["Introduction","Method","Results","Discussion","Conclusion"]:
        sents=[]
        for j in range(40):
            sents.append(f"Platform announcement coach passengers {' '.join(rng.sample(vocab,10))} recorded {j+3} observations [1].")
        secs.append({"title":t,"text":" ".join(sents)})
    good={"title":"Bus station announcements and delayed coaches","keywords":["announcements","coach","platform"],
      "abstract":"Passengers miss coaches when announcements hide platform changes inside polite sentences. This study compares wording, repetition and timing across twelve stations with observer counts and recall tests. Results show short announcements with the platform number first reduce missed departures and confusion. The conclusion recommends two repetitions, a written board update and consistent coach naming for passengers at every platform.",
      "sections":secs}
    bad=copy.deepcopy(good)
    bad["sections"][1]["text"]+=" ".join(["The the coach is a during (while kidneys, fumaric and transonic were logged) and classroom classroom repeats."]*30)
    g,b=writing_score(good),writing_score(bad)
    print("bom",g); print("ruim",b)
    assert g["faixa"]=="boa" and b["faixa"]=="ruim" and g["nota"]>b["nota"]+25
    print("TESTE ESCRITA OK bom passa ruim barra"); return 0

# INDICE-MARCA dragonfly/program/quality_check.py#P01-quality-report
def quality_report(a):
    """Return {score, min_score, approved, criteria:{name:{score,max,notes}}}."""
    crit = {}
    def add(name, score, maximum, notes):
        crit[name] = {"score": round(max(0, min(maximum, score)), 1),
                      "max": maximum, "notes": notes}
    if not isinstance(a, dict):
        a = {}
    secs = [s for s in a.get("sections", []) if isinstance(s, dict)] \
        if isinstance(a.get("sections"), list) else []
    titles = [s.get("title", "") for s in secs]
    body = " ".join(s.get("text", "") for s in secs)
    abstract = a.get("abstract", "") if isinstance(a.get("abstract"), str) else ""
    words = word_count(a)
    refs = a.get("references", []) if isinstance(a.get("references"), list) else []
    cited = _cited(body)

    # --- structure (10)
    notes, sc = [], 0
    _exp = _expected(a.get("article_type", ""))
    if titles == _exp:
        sc += 4
    else:
        notes.append(f"field sections: titles are {titles}, required exactly in this order for article_type={a.get('article_type')!r}: {_exp}; rename/reorder to match, do not add or remove sections")
    lens = [len(s.get("text", "").split()) for s in secs]
    if lens and min(lens) >= 120:
        sc += 2
    else:
        _short = [f"'{t}' has {n} words (add at least {120-n})" for t, n in zip(titles, lens) if n < 120]
        notes.append("section(s) under 120 words: " + ("; ".join(_short) if _short else "no sections at all; add the 5 required sections"))
    if lens and max(lens) <= 3 * max(1, min(lens)):
        sc += 1
    else:
        notes.append(f"sections unbalanced: longest '{titles[lens.index(max(lens))]}' {max(lens)} words vs shortest '{titles[lens.index(min(lens))]}' {min(lens)} words (longest must be <= 3x shortest = {3*max(1,min(lens))}); expand the shortest or trim the longest" if lens else "no sections to balance")
    abw = len(abstract.split())
    if 150 <= abw <= 250:
        sc += 2
    else:
        notes.append(f"field abstract: {abw} words, required 150-250 ({'add at least '+str(150-abw) if abw<150 else 'cut at least '+str(abw-250)} words)")
    kw = a.get("keywords", [])
    if isinstance(kw, list) and 3 <= len(kw) <= 6:
        sc += 1
    else:
        notes.append(f"field keywords: has {len(kw) if isinstance(kw,list) else 'not-a-list'} {kw!r}, required a list of 3-6 distinct keywords")
    add("structure", sc, 10, notes)

    # --- depth (15): 10-15 pages of substance, citations, evidence objects
    notes, sc = [], 0
    lo, hi = CFG.get("min_words", 4900), CFG.get("max_words", 8600)
    if lo <= words <= hi:
        sc += 7
    elif words >= lo * 0.6:
        sc += 3.5; notes.append(f"{words} words, outside {lo}-{hi} for 10-15 pages")
    else:
        notes.append(f"only {words} words, far below {lo} for 10 pages")
    _avg_sec = sum(lens) / len(lens) if lens else 0
    if lens and _avg_sec >= 700:
        sc += 3
    elif lens and _avg_sec >= 400:
        sc += 1.5; notes.append(f"sections average {_avg_sec:.0f} words (per section: {dict(zip(titles,lens))}); full points need average >=700: add about {int(700*len(lens)-sum(lens))} words across sections, total article aim 5500-6200 words")
    else:
        notes.append(f"sections shallow: average {_avg_sec:.0f} words (per section: {dict(zip(titles,lens))}); required average >=700 for full points (at least >=400 for half): expand every short section, total aim 5500-6200 words")
    density = len(cited) / max(1, words / 1000)
    if density >= 3:
        sc += 2
    elif density >= 1.5:
        sc += 1; notes.append(f"citation density {density:.1f} citations/1000 words ({len(cited)} citations in {words} words); full points need >=3.0, i.e. at least {int(-(-3*words//1000))} citations total: add {max(0,int(-(-3*words//1000))-len(cited))} more in-text [n] citations")
    else:
        notes.append(f"citation density {density:.1f} citations/1000 words ({len(cited)} citations in {words} words); required >=3.0 for full points (>=1.5 for half), i.e. at least {int(-(-3*words//1000))} citations total: cite references throughout every section except Conclusion")
    extras = sum(len(a.get(k, [])) for k in ("figures", "tables", "equations")
                 if isinstance(a.get(k), list))
    sc += 3 if extras >= 2 else (1.5 if extras == 1 else 0)
    if extras < 2:
        notes.append(f"evidence objects: {extras} total (figures={len(a.get('figures',[])) if isinstance(a.get('figures'),list) else 0}, tables={len(a.get('tables',[])) if isinstance(a.get('tables'),list) else 0}, equations={len(a.get('equations',[])) if isinstance(a.get('equations'),list) else 0}); full points need >=2: add {2-extras} table(s)/equation(s)/figure(s), each table/figure with caption and source")
    add("depth", sc, 15, notes)

    # --- references (20): grounded, linked, cited, recognized, current, precise
    notes, sc = [], 0
    if len(refs) >= 8:
        sc += 3
    elif len(refs) >= 5:
        sc += 2; notes.append(f"field references: {len(refs)} references; full points need >=8: add at least {8-len(refs)} structured reference(s), cite each in the text, keep first-citation numbering order")
    else:
        notes.append(f"field references: {len(refs)} references; required at least 5, full points >=8: add at least {8-len(refs)} structured reference(s) and cite each")
    structured = sum(1 for r in refs if isinstance(r, dict)
                     and all(r.get(k) for k in ("authors", "year", "title", "source")))
    linked = sum(1 for r in refs if isinstance(r, dict) and
                 (re.fullmatch(r"10\.\d{4,9}/[A-Za-z0-9._;()/:+-]+", str(r.get("doi", "")))
                  or re.fullmatch(r"https?://[^\s{}<>\\]+", str(r.get("url", "")))))
    _unstruct = [f"[{i}] missing {', '.join(k for k in ('authors','year','title','source') if not isinstance(r,dict) or not r.get(k))}"
                 for i, r in enumerate(refs, 1) if not (isinstance(r, dict) and all(r.get(k) for k in ("authors","year","title","source")))]
    if refs and structured == len(refs):
        sc += 3
    else:
        notes.append("unstructured reference(s): " + ("; ".join(_unstruct) if _unstruct else "references list is empty") + "; fill authors, year, title and source on each listed reference")
    _unlinked = [i for i, r in enumerate(refs, 1) if not (isinstance(r, dict) and
                 (re.fullmatch(r"10\.\d{4,9}/[A-Za-z0-9._;()/:+-]+", str(r.get("doi", "")))
                  or re.fullmatch(r"https?://[^\s{}<>\\]+", str(r.get("url", "")))))]
    if refs and linked == len(refs):
        sc += 3
    else:
        notes.append(f"reference(s) without valid DOI or clean link: {[f'[{i}] doi={refs[i-1].get(chr(39)+'doi'+chr(39)) if False else refs[i-1].get('doi')!r} url={refs[i-1].get('url')!r}' if isinstance(refs[i-1],dict) else f'[{i}] not an object' for i in _unlinked]}; give each a bare DOI like 10.1234/abc (no https://doi.org/ prefix) or a clean https url with no spaces/braces")
    rec = [_recognized(r) for r in refs]
    rec_idx = [i for i, s in enumerate(rec, 1) if s]
    _alias_hint = ("recognition is exact-text: set the reference 'database' field to an exact alias from theoretical-base-sources.json "
                   "(examples: 'scielo', 'oxford academic', 'cambridge university press', 'springer', 'elsevier', 'wiley', 'taylor francis', 'sage journals', 'nature', 'science', 'plos one', 'pubmed') "
                   "or put a recognized domain in 'url'/'source_site' (scielo.br, academic.oup.com, link.springer.com, tandfonline.com); BNCC/MEC never counts")
    _rec_desc = ", ".join(f"[{i}]={rec[i-1]['name']}" for i in rec_idx) or "none"
    _unrec_desc = ", ".join(f"[{i}] source={refs[i-1].get('source')!r} database={refs[i-1].get('database')!r}" for i in range(1, len(refs)+1) if i not in rec_idx and isinstance(refs[i-1], dict)) or "none"
    if len(rec_idx) >= 3:
        sc += 3
    else:
        notes.append(f"recognized scientific sources: {len(rec_idx)}/3 required (recognized: {_rec_desc}; NOT recognized: {_unrec_desc}); add/recognize at least {3-len(rec_idx)} more reference(s) — {_alias_hint}")
    _distinct = {rec[i-1]["name"] for i in rec_idx}
    if len(_distinct) >= 2:
        sc += 2
    else:
        notes.append(f"distinct recognized sources: {len(_distinct)}/2 required (has: {sorted(_distinct) or 'none'}; recognized refs: {_rec_desc}); add a reference from a different recognized source — {_alias_hint}")
    tb = next((s.get("text", "") for s in secs if s.get("title") == "Theoretical Background"), "")
    _tb_cited = _cited(tb)
    _tb_rec = {rec[n-1]["name"] for n in _tb_cited if 1 <= n <= len(rec) and rec[n-1]}
    if len(_tb_rec) >= 2:
        sc += 2
    else:
        notes.append(f"section 'Theoretical Background' cites {_tb_cited or 'nothing'}; recognized distinct sources among them: {sorted(_tb_rec) or 'none'} ({len(_tb_rec)}/2 required); inside Theoretical Background itself, cite recognized references ({_rec_desc}) from at least 2 different sources")
    _uncited = [i for i in range(1, len(refs) + 1) if i not in cited]
    if refs and not _uncited:
        sc += 1
    else:
        notes.append(f"reference(s) never cited in the text: {[f'[{i}]' for i in _uncited] if _uncited else 'references list is empty'}; cite each listed reference at least once in a section or remove it and renumber in first-citation order")
    # On-topic references (Paulo 2026-12-26; ajuste 2026-12-27 apos
    # amostra de 42): conta tema, sinonimo, sigla e base da disciplina
    # ate 2; generica repetida conhecida sem casamento nao conta.
    # Barra dura abaixo de 40% no tema ou metade generica repetida.
    _rtc = reference_topic_counts(a)
    _topic = _rtc["topic_words"]
    _topic_words = _stem_words
    _ontopic = _rtc["counted"]
    _offtopic = _rtc["offtopic"]
    _generic_rep = _rtc["generic_repeated"]
    if refs and (len(_ontopic) < 0.4 * len(refs) or len(_generic_rep) >= 0.5 * len(refs)):
        notes.append(f"off-topic/generic references: only {len(_ontopic)}/{len(refs)} references count on this theme (theme {len(_rtc['by_topic'])}, synonym/acronym {len(_rtc['by_synonym_or_acronym'])}, discipline base {len(_rtc['by_base'])} max 2, generic repeated {_generic_rep}); replace generic references {[f'[{i}] {refs[i-1].get(chr(39)+'title'+chr(39))!r}' if isinstance(refs[i-1], dict) else f'[{i}]' for i in _offtopic]} with references about this exact theme and cite each one in the text")
    # currency: literature must include recent work (classics still count
    # for the rest; this is 2 points, not a ban on old sources)
    pub_year = int(a["published_at"][:4]) if isinstance(a.get("published_at"), str) \
        and a["published_at"][:4].isdigit() else None
    years = [r.get("year") for r in refs if isinstance(r, dict)
             and isinstance(r.get("year"), int)]
    _recent = [(i, r.get("year")) for i, r in enumerate(refs, 1) if isinstance(r, dict) and isinstance(r.get("year"), int) and pub_year and pub_year - 9 <= r["year"] <= pub_year]
    if pub_year and len(_recent) >= 2:
        sc += 2
    elif pub_year and len(_recent) == 1:
        sc += 1; notes.append(f"recent references: 1/2 required from {pub_year-9}-{pub_year} (recent: {_recent}; all years: {years}); add at least 1 more reference published {pub_year-9}-{pub_year} and cite it")
    else:
        notes.append(f"recent references: 0/2 required from the last 10 years ({(pub_year-9) if pub_year else '?'}-{pub_year or '?'}; all years: {years}); add at least 2 references from that window and cite them" if pub_year else "field published_at missing/invalid, so reference currency cannot be proven: set published_at to a past UTC time like 2026-12-20T22:05:00Z and include 2 references from its last 10 years")
    # citation accuracy: every [n] must point at a real reference, no
    # duplicated reference, no future-dated reference
    out_of_range = [n for n in cited if not 1 <= n <= len(refs)]
    seen, dup_ref, _dup_pairs = {}, False, []
    for i, r in enumerate(refs, 1):
        if isinstance(r, dict):
            key = str(r.get("doi", "")).lower() or " ".join(norm(r.get("title", "")))
            if key and key in seen:
                dup_ref = True; _dup_pairs.append(f"[{seen[key]}] and [{i}] share {'DOI '+key if r.get('doi') else 'title '+repr(r.get('title'))}")
            elif key:
                seen[key] = i
    _future = [(i, r.get("year")) for i, r in enumerate(refs, 1) if isinstance(r, dict) and isinstance(r.get("year"), int) and pub_year and r["year"] > pub_year]
    future_ref = bool(_future)
    if not out_of_range and not dup_ref and not future_ref:
        sc += 1
    else:
        if out_of_range: notes.append(f"citation(s) {[f'[{n}]' for n in sorted(set(out_of_range))]} point to no reference: only {len(refs)} references exist ([1]-[{len(refs)}]); fix the number or add the reference")
        if dup_ref: notes.append("duplicated reference(s): " + "; ".join(_dup_pairs) + "; keep one copy, remove the other and renumber citations")
        if future_ref: notes.append(f"future-dated reference(s) {_future} after published_at year {pub_year}; correct the year or replace with a reference published in {pub_year} or earlier")
    add("references", sc, 20, notes)

    # --- coherence abstract <-> conclusion / title (15)
    notes, sc = [], 0
    def content_words(t):
        return {w for w in norm(t) if len(w) > 3 and w not in STOP}
    concl = next((s.get("text", "") for s in secs if s.get("title") == "Conclusion"), "")
    aw, cw, tw = content_words(abstract), content_words(concl), content_words(a.get("title", ""))
    overlap = len(aw & cw) / max(1, min(len(aw), len(cw))) if aw and cw else 0
    if overlap >= 0.35:
        sc += 7
    elif overlap >= 0.2:
        sc += 4; notes.append(f"abstract-conclusion shared vocabulary {overlap:.0%}; full points need >=35%: reuse the abstract's key terms (objective, method, main result) in the Conclusion section")
    else:
        notes.append(f"abstract-conclusion shared vocabulary {overlap:.0%}; required >=35% for full points (>=20% for partial): rewrite the Conclusion reusing the abstract's key terms for objective, method and main result")
    low = abstract.lower()
    _part_defs = [("objective", ["objective", "aim", "purpose", "goal"]),
                  ("method", ["method", "approach", "review", "analysis", "study", "design"]),
                  ("result", ["result", "finding", "show", "found", "evidence"]),
                  ("conclusion", ["conclusion", "conclude", "therefore", "contribute"])]
    _missing_parts = [(name, ws) for name, ws in _part_defs if not any(w in low for w in ws)]
    parts = 4 - len(_missing_parts)
    sc += parts  # up to 4
    if parts < 4:
        notes.append("field abstract missing part(s): " + "; ".join(f"{name} (add a sentence using one of {ws})" for name, ws in _missing_parts))
    _title_overlap = len(tw & aw) / len(tw) if tw else 0
    if tw and _title_overlap >= 0.4:
        sc += 4
    elif tw and tw & aw:
        sc += 2; notes.append(f"title words in abstract: {_title_overlap:.0%} (missing title terms: {sorted(tw-aw)}); full points need >=40%: use at least {max(1,int(-(-0.4*len(tw)//1)))} of the title's key terms in the abstract")
    else:
        notes.append(f"title words in abstract: 0% (title terms: {sorted(tw)}); required >=40%: use the title's key terms in the abstract")
    add("coherence", sc, 15, notes)

    # --- peer_review (10): what a congress/journal board looks for.
    # Verifiable proxies only; true novelty/correctness need a human.
    notes, sc = [], 0
    sec_text = {s.get("title", ""): s.get("text", "") for s in secs}
    intro = sec_text.get("Introduction", "").lower()
    method = (sec_text.get("Method") or sec_text.get("Approach") or "").lower()
    results = (sec_text.get("Results and Discussion")
               or sec_text.get("Development and Discussion") or "")
    problem = sum(1 for w in ("problem", "question", "gap", "challenge",
                              "lack", "unknown", "uncertain", "objective", "aim")
                  if w in intro) + (1 if "?" in intro else 0)
    sc += 2 if problem >= 2 else (1 if problem == 1 else 0)
    if problem < 2: notes.append(f"section 'Introduction': problem/question markers found {problem}/2 required; state the problem explicitly using at least 2 of: problem, question, gap, challenge, lack, unknown, uncertain, objective, aim, and/or a '?' research question")
    contrib_text = (abstract + " " + intro + " " + concl).lower()
    contrib = sum(1 for w in ("contribut", "novel", "original", "advance",
                              "extend", "fill the gap", "new approach",
                              "new model", "new framework") if w in contrib_text)
    sc += 2 if contrib >= 2 else (1 if contrib == 1 else 0)
    if contrib < 2: notes.append(f"abstract+Introduction+Conclusion: contribution markers found {contrib}/2 required; state the contribution explicitly using at least 2 of: contribution, novel, original, advance, extend, fill the gap, new approach, new model, new framework")
    method_detail = sum(1 for w in ("step", "criteria", "selection", "sample",
                                    "data", "source", "search", "inclusion",
                                    "exclusion", "protocol", "procedure",
                                    "analysis", "compare", "review", "method")
                        if w in method)
    sc += 2 if method_detail >= 5 else (1 if method_detail >= 3 else 0)
    if method_detail < 5: notes.append(f"Method/Approach section: method-detail markers found {method_detail}/5 required for full points (>=3 for half); describe the procedure using at least 5 of: step, criteria, selection, sample, data, source, search, inclusion, exclusion, protocol, procedure, analysis, compare, review, method")
    res_cites = len(_cited(results))
    res_nums = len(re.findall(r"\d+(?:\.\d+)?%?", results))
    res_mark = sum(1 for w in ("result", "finding", "show", "found",
                               "evidence", "indicat", "demonstrat", "reveal")
                   if w in results.lower())
    if res_cites >= 3 and res_mark >= 2 and (res_nums >= 5 or extras >= 1):
        sc += 2
    elif res_cites >= 1 and res_mark >= 1:
        sc += 1; notes.append(f"Results/Development section: citations={res_cites} (need >=3), result markers={res_mark} (need >=2 of result/finding/show/found/evidence/indicates/demonstrates/reveal), numbers={res_nums} (need >=5 numbers or >=1 figure/table/equation, has {extras}); add the missing citations/numbers/evidence object")
    else:
        notes.append(f"Results/Development section: citations={res_cites} (need >=3), result markers={res_mark} (need >=2), numbers={res_nums} (need >=5 or an evidence object); prove results with cited, numeric evidence")
    rw = content_words(results)
    follow = len(rw & cw) / max(1, min(len(rw), len(cw))) if rw and cw else 0
    sc += 2 if follow >= 0.3 else (1 if follow >= 0.2 else 0)
    if follow < 0.3: notes.append(f"Conclusion vs Results shared vocabulary {follow:.0%}; full points need >=30% (>=20% for half): make the Conclusion restate the Results' key terms and findings")
    add("peer_review", sc, 10, notes)

    # --- repetition (10)
    notes, sc = [], 10
    sents = [" ".join(norm(s)) for s in _sentences(abstract + " " + body)]
    dup = [s for s in set(sents) if sents.count(s) > 1 and len(s.split()) >= 8]
    if dup:
        sc -= min(4, len(dup)); notes.append(f"{len(dup)} repeated sentence(s), each must appear once (rewrite/remove repeats): " + "; ".join(f"'{d[:90]}...' x{sents.count(d)}" for d in sorted(dup)[:3]))
    paras = [" ".join(norm(p)) for p in re.split(r"\n\s*\n", body) if len(p.split()) >= 20]
    _duppara = [p_ for p_ in set(paras) if paras.count(p_) > 1]
    if _duppara:
        sc -= 3; notes.append("duplicate paragraph(s), keep one copy: " + "; ".join(f"'{p_[:90]}...' x{paras.count(p_)}" for p_ in sorted(_duppara)[:2]))
    sh = [_shingles(norm(s.get("text", ""))) for s in secs]
    _pairs = [(_sim(sh[i], sh[j]), titles[i], titles[j]) for i in range(len(sh)) for j in range(i + 1, len(sh))]
    worst, _wa, _wb = max(_pairs, default=(0, "", ""))
    if worst >= 0.35:
        sc -= 3; notes.append(f"sections '{_wa}' x '{_wb}' too similar: similarity {worst:.2f}, must be under 0.35; rewrite shared passages")
    elif worst >= 0.2:
        sc -= 1.5; notes.append(f"sections '{_wa}' x '{_wb}' somewhat similar: similarity {worst:.2f}; full points need under 0.20; rewrite shared passages")
    _absim = _sim(_shingles(norm(abstract)), _shingles(norm(body)))
    if _absim >= 0.35:
        sc -= 2; notes.append(f"abstract copied from body: similarity {_absim:.2f}, must be under 0.35; rewrite the abstract in its own words")
    add("repetition", sc, 10, notes)

    # --- readability (10)
    notes, sc = [], 0
    sl = [len(s.split()) for s in _sentences(body)]
    if sl:
        avg = sum(sl) / len(sl)
        sc += 5 if avg <= 25 else (3 if avg <= 35 else 0)
        if avg > 25:
            notes.append(f"average sentence {avg:.1f} words over {len(sl)} sentences; full points need <=25 (<=35 partial): split long sentences, aim 15-22 words each")
        _long_sents = [(len(x.split()), x) for x in _sentences(body) if len(x.split()) > 60]
        long_ = len(_long_sents)
        sc += 3 if not long_ else max(0, 3 - long_)
        if long_:
            notes.append(f"{long_} sentence(s) over 60 words (lengths: {sorted((n for n, _ in _long_sents), reverse=True)}; longest starts '{max(_long_sents)[1][:90]}...'); split every sentence over 60 words")
        _para_secs = [(s.get("title", ""), len(p.split())) for s in secs for p in re.split(r"\n\s*\n", s.get("text", "")) if p.strip()]
        paras_w = [n for _, n in _para_secs]
        sc += 2 if paras_w and max(paras_w) <= 350 else 0
        if paras_w and max(paras_w) > 350:
            _big = [(t, n) for t, n in _para_secs if n > 350]
            notes.append(f"paragraph(s) over 350 words: {_big}; required every paragraph <=350 words: insert blank-line paragraph breaks (\\n\\n in the JSON text) so no paragraph exceeds 350 words, aim under 300")
    else:
        notes.append("no readable body text")
    add("readability", sc, 10, notes)

    # --- originality (10): lexical diversity, unique shingles, no filler
    notes, sc = [], 0
    vocab = norm(body)
    if vocab:
        ttr = len(set(vocab)) / len(vocab)
        sc += 5 if ttr >= 0.18 else (3 if ttr >= 0.12 else 1)
        if ttr < 0.18:
            notes.append(f"lexical diversity {ttr:.2f} ({len(set(vocab))} distinct words / {len(vocab)} total); full points need >=0.18 (>=0.12 partial): vary vocabulary, avoid repeating the same terms, aim total 5500-6200 words")
        all_sh = [" ".join(vocab[i:i+8]) for i in range(max(0, len(vocab) - 7))]
        uniq = len(set(all_sh)) / max(1, len(all_sh))
        sc += 5 if uniq >= 0.95 else (3 if uniq >= 0.85 else 0)
        if uniq < 0.95:
            notes.append(f"repeated phrasing: unique 8-word sequences {uniq:.2f}; full points need >=0.95 (>=0.85 partial): rewrite repeated phrases instead of reusing the same wording")
    else:
        notes.append("empty body")
    add("originality", sc, 10, notes)

    score = round(sum(c["score"] for c in crit.values()), 1)
    # Rigorous gate: high total is not enough - ANY weak criterion bars.
    weak = [k for k, v in crit.items() if v["score"] < v["max"] * CRITERION_MIN]
    hard = []
    if not (CFG.get("min_words", 4900) <= words <= CFG.get("max_words", 8600)):
        hard.append(f"words {words} outside {CFG.get('min_words',4900)}-{CFG.get('max_words',8600)} (10-15 pages)")
    if len(rec_idx) < 3:
        hard.append(f"recognized scientific sources {len(rec_idx)}/3 required (recognized: {_rec_desc}; NOT recognized: {_unrec_desc}); fix exactly as in the references note above")
    if refs and linked < len(refs):
        hard.append(f"reference(s) {[f'[{i}]' for i in _unlinked]} without valid DOI or clean link; give each a bare DOI or clean https url")
    if dup:
        hard.append("repeated sentence(s): " + "; ".join(f"'{d[:90]}...' x{sents.count(d)}" for d in sorted(dup)[:3]))
    if out_of_range:
        hard.append(f"citation(s) {[f'[{n}]' for n in sorted(set(out_of_range))]} point to no reference (only [1]-[{len(refs)}] exist)")
    if dup_ref:
        hard.append("duplicated reference(s): " + "; ".join(_dup_pairs))
    if not cited:
        hard.append("no in-text citations at all: cite references throughout the sections with [n] markers; a reference list alone does not ground the paper")
    if _uncited:
        hard.append(f"reference(s) {[f'[{i}]' for i in _uncited]} never cited in the text; cite each listed reference at least once or remove it and renumber in first-citation order")
    if refs and (len(_ontopic) < 0.4 * len(refs) or len(_generic_rep) >= 0.5 * len(refs)):
        hard.append(f"generic/off-topic references: only {len(_ontopic)}/{len(refs)} references count on this theme (theme {len(_rtc['by_topic'])}, synonym/acronym {len(_rtc['by_synonym_or_acronym'])}, discipline base {len(_rtc['by_base'])} max 2, generic repeated {_generic_rep}); replace off-topic references {[f'[{i}]' for i in _offtopic]} with references about the exact theme and cite each in the text")
    # Extra safe quality gates (Paulo 2026-12-26), only clear cases so
    # good papers are not barred by false alarm.
    _broken = re.findall(r"\b(?:is|are|was|were)\s+(?:a|an|the)\s+(?:during|between|among|within|across)\b|\b(?:parties|studies|results|findings|systems|methods)\s+is\b|\b(the|a|an|of|to|in)\s+\1\b",
                         (abstract + " " + body).lower())
    if _broken:
        hard.append("broken sentence(s) detected (grammar template error like 'is a during' or plural subject with 'is'); rewrite the broken sentence(s) in correct English")
    _first = next((c for c in abstract.strip() if c.isalpha()), "")
    if _first and _first.islower():
        hard.append("abstract starts with a lowercase letter (proper name in lowercase); capitalize the first word of the abstract")
    if concl and _topic and not (_topic_words(concl) & _topic):
        hard.append("generic template conclusion: the Conclusion mentions no distinctive word from the title/keywords; rewrite it about this exact theme and its results")
    # Weak/generic theme (Paulo 2026-12-26): only unpublished, strong
    # themes. Strong = specific, with a real anchor in the discipline,
    # not a generic teaching mould. Clear mould phrases only, so a
    # specific good title is not barred by false alarm.
    _title_low = " " + re.sub(r"[^a-z0-9 ]", " ", a.get("title", "").lower()) + " "
    _MOULD = ["creativity and problem solving", "critical thinking and problem solving",
              "in project weeks", "in the classroom", "classroom activities",
              "teaching and learning strategies", "student engagement strategies",
              "21st century skills", "innovative approaches to teaching",
              "exploring the world of", "the importance of education",
              "learning outcomes and assessment", "hands on learning activities",
              "fun and engaging activities", "a comprehensive guide to",
              "an introduction to the world of", "understanding the basics of"]
    _mould_hit = [m for m in _MOULD if f" {m} " in _title_low or f" {m}:" in a.get("title","").lower()]
    _distinct_title = _topic_words(a.get("title", ""))
    if _mould_hit or len(_distinct_title) < 2:
        hard.append(f"weak/generic theme: title {a.get('title')!r} uses a generic teaching mould {_mould_hit or 'with fewer than 2 distinctive theme words'}; choose an unpublished, strong theme: specific, with a real anchor in the discipline (a named place, person, organism, mechanism, work, event or concrete problem), not a generic mould and not a repeated series")
    _table_errors = []
    for _t in a.get("tables", []) if isinstance(a.get("tables"), list) else []:
        _rows = _t.get("rows", []) if isinstance(_t, dict) else []
        if not _rows:
            continue
        _labels = [str(r[0]).strip().lower() for r in _rows[1:] if isinstance(r, list) and r]
        if len(_labels) != len(set(_labels)):
            _table_errors.append("duplicate row label (swapped/duplicated indicator)")
        _head = [str(h) for h in _rows[0]] if isinstance(_rows[0], list) else []
        for _ci, _h in enumerate(_head):
            if "%" in _h or "percent" in _h.lower():
                for _r in _rows[1:]:
                    if isinstance(_r, list) and _ci < len(_r):
                        _m = re.search(r"\d+(?:\.\d+)?", str(_r[_ci]))
                        if _m and float(_m.group()) > 100:
                            _table_errors.append(f"percentage over 100 in column {_h!r}: {_r[_ci]!r} (swapped indicator)")
    if _table_errors:
        hard.append("table indicator error: " + "; ".join(sorted(set(_table_errors))) + "; fix the table values/labels")
    _lac = a.get("lacunas") if isinstance(a.get("lacunas"), dict) else {}
    if _lac and _barreira_loteB is None:
        hard.append("barreiras lote B: modulo ausente com registro presente, barrado por seguranca")
    for _item, _reg in sorted(_lac.items(), key=lambda kv: str(kv[0])):
        try:
            _n = int(_item)
        except Exception:
            hard.append(f"barreiras lote B: item invalido {_item!r}")
            continue
        hard.extend(_barreira_loteB(_n, _reg))
    _writing = writing_score(a)
    if _writing["faixa"] == "ruim":
        hard.append(f"writing quality { _writing['nota']}/100 (ruim, minimum 55, separate from references); penalties {_writing['penalidades']}; rewrite nonsense/broken/repeated mould sentences about this exact theme")
    return {"score": score, "min_score": MIN_SCORE, "writing": _writing,
            "criterion_min_fraction": CRITERION_MIN,
            "weak_criteria": weak, "hard_failures": hard,
            "approved": score >= MIN_SCORE and not weak and not hard,
            "criteria": crit}

# INDICE-MARCA dragonfly/program/quality_check.py#P02-correction-block
def correction_block(rep, slug=""):
    """Self-sufficient block for the Muse that wrote the paper: where, current value,
    required value and exact action for every barred item, no
    interpretation needed (Paulo 2026-12-21)."""
    lines = ["=== DRAGONFLY CORRECTION REPORT - for the Muse that wrote the paper ===",
             f"Article slug: {slug or '(see JSON slug field)'}",
             "Fix ONLY the items below. Do not change the slug, discipline or article_type.",
             "Return the COMPLETE corrected JSON (not a diff, not an explanation).",
             "Exact targets: total 5500-6200 words (hard range 4900-8600, PDF 10-15 pages); abstract 150-250 words with objective/method/result/conclusion sentences; "
             "keywords 3-6; 5 sections in the required order, each >=120 words and cited (except Conclusion); references >=8, each with authors/year/title/source + bare DOI or clean https url, "
             ">=3 from recognized sources (exact alias in 'database', e.g. 'scielo', 'oxford academic', 'springer', 'taylor francis'), >=2 distinct recognized, Theoretical Background citing >=2 distinct recognized, "
             ">=2 references from the last 10 years, every reference cited, numbering in first-citation order; sentences average <=25 words, none over 60; paragraphs <=350 words separated by blank lines; no repeated sentence."]
    n = 0
    for h in rep.get("hard_failures", []):
        n += 1; lines.append(f"{n}. [HARD FAILURE - must fix] {h}")
    if rep.get("writing"):
        _w = rep["writing"]
        lines.append(f"  writing (separate): {_w['nota']}/100 {_w['faixa']} penalties {_w['penalidades']}")
    for name, c in rep["criteria"].items():
        for note in c["notes"]:
            n += 1; lines.append(f"{n}. [criterion {name} {c['score']}/{c['max']}] {note}")
    if n == 0:
        lines.append("No corrections: quality approved.")
    lines.append("=== END OF CORRECTION REPORT ===")
    return "\n".join(lines)

# INDICE-MARCA dragonfly/program/quality_check.py#P03-format-report
def format_report(rep, slug=""):
    lines = [f"Quality score: {rep['score']}/100 "
             f"({'APPROVED' if rep['approved'] else 'BARRED'}, minimum {rep['min_score']}, "
             f"every criterion >= {int(rep.get('criterion_min_fraction',0.8)*100)}%)"]
    if rep.get("weak_criteria"):
        lines.append("  WEAK CRITERIA (barred): " + ", ".join(rep["weak_criteria"]))
    if rep.get("hard_failures"):
        lines.append("  HARD FAILURES: " + "; ".join(rep["hard_failures"]))
    for name, c in rep["criteria"].items():
        line = f"  {name}: {c['score']}/{c['max']}"
        if c["notes"]:
            line += " — " + "; ".join(c["notes"])
        lines.append(line)
    if not rep["approved"]:
        lines.append(correction_block(rep, slug))
    return "\n".join(lines)

# INDICE-MARCA dragonfly/program/quality_check.py#P04-main
if __name__ == "__main__":
    if sys.argv[1:] == ["--teste-escrita"]:
        raise SystemExit(_writing_teste())
    args = [x for x in sys.argv[1:] if x != "--json"]
    a = json.load(open(args[0], encoding="utf-8"))
    rep = quality_report(a)
    print(json.dumps(rep, ensure_ascii=False, indent=2) if "--json" in sys.argv
          else format_report(rep, a.get("slug", "") if isinstance(a, dict) else ""))
    sys.exit(0 if rep["approved"] else 1)
