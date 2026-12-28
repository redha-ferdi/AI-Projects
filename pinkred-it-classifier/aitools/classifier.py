# Project: pinkred-it-classifier
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

"""Multinomial Naive Bayes, Laplace smoothing, confidence and abstention."""
from collections import Counter, defaultdict
import json
import math
from pathlib import Path
from .text import tokens

LABELS = {"Réseau", "Infrastructure", "Sécurité", "Applicatif"}
UNKNOWN = "ABSTAIN"

def load_dataset(path, allow_abstain=False):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    labels = LABELS | ({UNKNOWN} if allow_abstain else set())
    if not isinstance(data, list) or not data:
        raise ValueError("Dataset must be a non-empty list")
    for item in data:
        if (not isinstance(item, dict) or set(item) != {"text", "label"}
                or item["label"] not in labels or not tokens(item["text"])):
            raise ValueError("Invalid training/evaluation record")
    return data

class Classifier:
    def __init__(self, records, alpha=1.0, min_probability=.58, min_margin=.18,
                 min_coverage=.30):
        if not math.isfinite(alpha) or alpha <= 0:
            raise ValueError("alpha must be positive")
        if not all(math.isfinite(x) and 0 <= x <= 1 for x in
                   (min_probability, min_margin, min_coverage)):
            raise ValueError("Invalid abstention threshold")
        self.alpha, self.min_probability, self.min_margin = alpha, min_probability, min_margin
        self.min_coverage = min_coverage
        self.documents, self.words, self.vocab = Counter(), defaultdict(Counter), set()
        for row in records:
            label = row["label"]
            if label not in LABELS:
                raise ValueError("Unsupported training label")
            terms = tokens(row["text"])
            if not terms:
                raise ValueError("Empty training text")
            self.documents[label] += 1
            self.words[label].update(terms)
            self.vocab.update(terms)
        if set(self.documents) != LABELS:
            raise ValueError("Every category requires training examples")
        self.log_prior = {l: math.log(self.documents[l] / sum(self.documents.values()))
                          for l in LABELS}
        self.denominator = {l: sum(self.words[l].values()) + alpha * len(self.vocab)
                            for l in LABELS}

    def _weight(self, label, term):
        return math.log((self.words[label][term] + self.alpha) / self.denominator[label])

    def predict(self, text):
        terms = tokens(text)
        known = [t for t in terms if t in self.vocab]
        coverage = len(known) / len(terms) if terms else 0
        base = {"known_terms": len(known), "term_count": len(terms),
                "coverage": round(coverage, 4), "review_required": True,
                "unknown_terms": sorted(set(terms) - self.vocab)[:20]}
        if not known:
            return dict(base, label=UNKNOWN, reason="No known terms", model_probability=None,
                        margin=None, probabilities=[], evidence=[])
        scores = [(l, self.log_prior[l] + sum(self._weight(l,t) for t in known))
                  for l in sorted(LABELS)]
        top = max(s for _,s in scores)
        z = sum(math.exp(s-top) for _,s in scores)
        ranked = sorted(((l, math.exp(s-top)/z) for l,s in scores), key=lambda x:(-x[1],x[0]))
        label, prob = ranked[0]
        second, second_prob = ranked[1]
        margin = prob - second_prob
        reason = ("Low vocabulary coverage" if coverage < self.min_coverage else
                  "Low model score" if prob < self.min_probability else
                  "Close competing categories" if margin < self.min_margin else "Candidate identified")
        # Explain log-likelihood differences relative to the second-ranked class.
        evidence = sorted(({"term":t,"occurrences":n,
                            "log_advantage":round(n*(self._weight(label,t)-self._weight(second,t)),4)}
                           for t,n in Counter(known).items()),
                          key=lambda x:(-abs(x["log_advantage"]),x["term"]))[:10]
        return dict(base, label=label if reason=="Candidate identified" else UNKNOWN,
                    candidate=label, reason=reason, model_probability=round(prob,4),
                    margin=round(margin,4), probabilities=[{"label":l,"score":round(p,4)} for l,p in ranked],
                    evidence=evidence)

def evaluate(model, records):
    rows = []
    order = sorted(LABELS) + [UNKNOWN]
    matrix = {true:{pred:0 for pred in order} for true in order}
    for record in records:
        prediction = model.predict(record["text"])["label"]
        expected = record["label"]
        matrix[expected][prediction] += 1
        rows.append({"text":record["text"],"expected":expected,"predicted":prediction,
                     "correct":prediction==expected})
    good=sum(r["correct"] for r in rows)
    accepted=[r for r in rows if r["predicted"]!=UNKNOWN]
    metrics={}
    for l in order:
        tp=matrix[l][l]
        predicted=sum(matrix[x][l] for x in order)
        actual=sum(matrix[l].values())
        metrics[l]={"support":actual,"precision":round(tp/predicted,4) if predicted else None,
                    "recall":round(tp/actual,4) if actual else None}
    return {"count":len(rows),"correct":good,"accuracy":round(good/len(rows),4) if rows else None,
            "coverage":round(len(accepted)/len(rows),4) if rows else None,
            "accepted_accuracy":round(sum(r["correct"] for r in accepted)/len(accepted),4) if accepted else None,
            "labels":order,"confusion_matrix":matrix,"per_label":metrics,
            "note":"Small synthetic holdout; not a production benchmark. Model scores are not calibrated.",
            "results":rows}
