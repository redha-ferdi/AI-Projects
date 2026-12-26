"""Multinomial Naive Bayes with Laplace smoothing and abstention."""
from collections import Counter,defaultdict
import json
import math
from pathlib import Path
from .text import tokens

LABELS={"Réseau","Infrastructure","Sécurité","Applicatif"}

def load_dataset(path,allow_abstain=False):
    data=json.loads(Path(path).read_text(encoding="utf-8"))
    labels=LABELS|({"ABSTAIN"} if allow_abstain else set())
    if not isinstance(data,list) or not data: raise ValueError("Dataset must be a non-empty list")
    for item in data:
        if not isinstance(item,dict) or set(item)!={"text","label"} or item["label"] not in labels or not tokens(item["text"]):
            raise ValueError("Invalid training/evaluation record")
    return data

class Classifier:
    def __init__(self,records):
        self.documents=Counter()
        self.words=defaultdict(Counter)
        self.vocab=set()
        for row in records:
            label=row["label"]
            if label not in LABELS: raise ValueError("Unsupported training label")
            terms=tokens(row["text"])
            if not terms: raise ValueError("Empty training text")
            self.documents[label]+=1;self.words[label].update(terms);self.vocab.update(terms)
        if set(self.documents)!=LABELS: raise ValueError("Every category requires training examples")

    def predict(self,text):
        known=[t for t in tokens(text) if t in self.vocab]
        if not known:
            return {"label":"ABSTAIN","reason":"No known terms","model_probability":None,"review_required":True}
        scores=[]
        n=sum(self.documents.values())
        for label in sorted(self.documents):
            count=self.words[label]
            denominator=sum(count.values())+len(self.vocab)
            score=math.log(self.documents[label]/n)+sum(math.log((count[t]+1)/denominator) for t in known)
            scores.append((label,score))
        top=max(s for _,s in scores)
        z=sum(math.exp(s-top) for _,s in scores)
        ranked=sorted(((label,math.exp(s-top)/z) for label,s in scores),key=lambda p:(-p[1],p[0]))
        label,prob=ranked[0]
        margin=prob-ranked[1][1]
        abstain=prob<0.58 or margin<0.18
        return {"label":"ABSTAIN" if abstain else label,"candidate":label,
                "model_probability":round(prob,4),"margin":round(margin,4),
                "known_terms":len(known),"review_required":True}

def evaluate(model,records):
    rows=[]
    for row in records:
        prediction=model.predict(row["text"])["label"]
        rows.append({"text":row["text"],"expected":row["label"],"predicted":prediction,"correct":prediction==row["label"]})
    good=sum(r["correct"] for r in rows)
    return {"count":len(rows),"correct":good,"accuracy":round(good/len(rows),4) if rows else None,
            "note":"Small synthetic holdout; not a production benchmark.","results":rows}
