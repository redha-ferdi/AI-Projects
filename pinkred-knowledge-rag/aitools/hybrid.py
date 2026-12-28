# Project: pinkred-knowledge-rag
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

"""Optional local embedding retrieval plus BM25, with reciprocal rank fusion."""
import json, math, re
from urllib.request import build_opener, ProxyHandler, Request
from .local_llm import NoRedirect
from .retrieval import BM25Index
URL="http://127.0.0.1:11434/api/embed"
def embed(texts, model):
    if not isinstance(model,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,100}",model) or model.lower().endswith((":cloud","-cloud")):
        raise ValueError("Use an installed local embedding model")
    body=json.dumps({"model":model,"input":texts,"truncate":False}).encode()
    opener=build_opener(ProxyHandler({}),NoRedirect())
    with opener.open(Request(URL,data=body,headers={"Content-Type":"application/json"}),timeout=60) as response:
        raw=response.read(8388609)
    if len(raw)>8388608:raise ValueError("Embedding response too large")
    obj=json.loads(raw)
    if not isinstance(obj,dict):raise ValueError("Invalid embedding response")
    return obj.get("embeddings")
def normalized(v):
    if not isinstance(v,list) or not v or len(v)>8192 or any(type(x) not in (int,float) or not math.isfinite(x) for x in v):
        raise ValueError("Invalid embedding vector")
    norm=math.hypot(*v)
    if not math.isfinite(norm) or norm==0:raise ValueError("Invalid embedding norm")
    return [x/norm for x in v]
def hybrid_answer(query,docs,model,limit=3,min_similarity=.52):
    if not 1<=limit<=10 or not 0<=min_similarity<=1:raise ValueError("Invalid retrieval parameters")
    index=BM25Index(docs)
    lexical=index.search(query,limit=10)
    if not docs:return index.answer(query,limit)
    vectors=embed([query]+[d["title"]+" "+d["text"] for d in docs],model)
    if not isinstance(vectors,list) or len(vectors)!=len(docs)+1:raise ValueError("Unexpected vector count")
    q,*rows=map(normalized,vectors)
    if any(len(v)!=len(q) for v in rows):raise ValueError("Inconsistent vector dimensions")
    sem=sorted(((d["id"],sum(a*b for a,b in zip(q,v))) for d,v in zip(docs,rows)),key=lambda x:(-x[1],x[0]))
    sem=[(key,score) for key,score in sem if score>=min_similarity][:10]
    ranking={}
    for i,r in enumerate(lexical,1):ranking[r["id"]]=1/(60+i)
    for i,(key,score) in enumerate(sem,1):ranking[key]=ranking.get(key,0)+1/(60+i)
    lex={r["id"]:r for r in lexical};semantic=dict(sem);by_id={d["id"]:d for d in docs}
    sources=[]
    for key in sorted(ranking,key=lambda k:(-ranking[k],k))[:limit]:
        d=by_id[key]
        sources.append({"id":key,"title":d["title"],"excerpt":d["text"],"score":round(ranking[key],6),"bm25_score":lex.get(key,{}).get("score"),"cosine_similarity":round(semantic[key],4) if key in semantic else None,"coverage":lex.get(key,{}).get("coverage"),"matched_terms":lex.get(key,{}).get("matched_terms",[])})
    return {"mode":"hybrid","question":query,"found":bool(sources),"sources":sources,"message":"Vérifier la pertinence des sources ; seuil sémantique expérimental." if sources else "Aucune source retenue."}
def retrieve(query,docs,embedding_model=None):
    if embedding_model:
        try:return hybrid_answer(query,docs,embedding_model)
        except (ValueError,OSError,OverflowError) as exc:
            result=BM25Index(docs).answer(query)
            result["retrieval_warning"]="Embeddings indisponibles ou invalides ; recherche BM25 conservée."
            return result
    return BM25Index(docs).answer(query)
