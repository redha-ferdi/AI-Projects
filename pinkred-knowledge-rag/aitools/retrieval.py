# Project: pinkred-knowledge-rag
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

"""BM25 lexical index with coverage gate and source attribution."""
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

class BM25Index:
    def __init__(self, docs, k1=1.2, b=.75):
        if not math.isfinite(k1) or k1<=0 or not 0<=b<=1: raise ValueError("Invalid BM25 parameters")
        self.docs=list(docs);self.k1=k1;self.b=b
        self.sequences=[tokens(d["title"]+" "+d["text"]) for d in self.docs]
        self.counts=[Counter(s) for s in self.sequences]
        self.avg=sum(map(len,self.sequences))/len(self.docs) if self.docs else 0
        self.df=Counter(term for seq in self.sequences for term in set(seq))
    def search(self, query, limit=3, min_coverage=.5):
        if not isinstance(limit,int) or not 1<=limit<=10: raise ValueError("Invalid result limit")
        if not math.isfinite(min_coverage) or not 0<=min_coverage<=1: raise ValueError("Invalid coverage")
        q=set(tokens(query))
        if not q or not self.avg:return []
        matches=[]
        for doc,seq,tf in zip(self.docs,self.sequences,self.counts):
            shared=q & tf.keys()
            coverage=len(shared)/len(q)
            if not shared or coverage<min_coverage:continue
            score=sum(math.log(1+(len(self.docs)-self.df[t]+.5)/(self.df[t]+.5))
                      *(tf[t]*(self.k1+1))/(tf[t]+self.k1*(1-self.b+self.b*len(seq)/self.avg))
                      for t in sorted(shared))
            matches.append({"id":doc["id"],"title":doc["title"],"excerpt":doc["text"],
                            "score":round(score,6),"coverage":round(coverage,4),
                            "matched_terms":sorted(shared)})
        return sorted(matches,key=lambda r:(-r["score"],r["id"]))[:limit]
    def answer(self,query,limit=3):
        matches=self.search(query,limit)
        return {"mode":"extractive","question":query,"found":bool(matches),"sources":matches,
                "message":"Consulter les extraits ci-dessous avant décision." if matches else
                "Aucun document pertinent trouvé ; solliciter un spécialiste."}

def search(query,docs,limit=3):
    return BM25Index(docs).search(query,limit)

def answer(query,docs):
    return BM25Index(docs).answer(query)
