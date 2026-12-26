"""BM25 lexical retrieval; no embeddings or external services."""
from collections import Counter
import json
import math
from pathlib import Path
from .text import tokens

def load_knowledge(path):
    docs=json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(docs,list) or not docs: raise ValueError("Knowledge base must be a non-empty list")
    seen=set()
    for doc in docs:
        if not isinstance(doc,dict) or set(doc)!={"id","title","text"} or any(not isinstance(doc[k],str) or not doc[k].strip() for k in doc):
            raise ValueError("Invalid knowledge entry")
        if doc["id"] in seen: raise ValueError("Duplicate knowledge ID")
        seen.add(doc["id"])
    return docs

def search(query,docs,limit=3):
    if not 1<=limit<=10: raise ValueError("Invalid result limit")
    q=set(tokens(query))
    if not q or not docs:return []
    terms=[tokens(d["title"]+" "+d["text"]) for d in docs]
    avg=sum(map(len,terms))/len(terms)
    if avg==0:return []
    df=Counter(t for seq in terms for t in set(seq))
    results=[]
    for doc,seq in zip(docs,terms):
        tf=Counter(seq);score=0.0
        # Avoid returning one coincidental match from an otherwise unrelated question.
        if len(q & set(tf)) < math.ceil(len(q)/2): continue
        for term in q:
            if not tf[term]:continue
            idf=math.log(1+(len(docs)-df[term]+0.5)/(df[term]+0.5))
            score+=idf*(tf[term]*2.2)/(tf[term]+1.2*(0.25+0.75*len(seq)/avg))
        if score>0:
            results.append({"id":doc["id"],"title":doc["title"],"excerpt":doc["text"],"score":round(score,6)})
    return sorted(results,key=lambda r:(-r["score"],r["id"]))[:limit]

def answer(query,docs):
    matches=search(query,docs)
    return {"mode":"extractive","question":query,"found":bool(matches),"sources":matches,
            "message":"Consulter les extraits ci-dessous avant décision." if matches else "Aucun document pertinent trouvé ; solliciter un spécialiste."}
