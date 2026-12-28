# Project: pinkred-ai-agents
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

"""Supervised triage planning workflow: no tools, shell commands or ticket writes."""
import argparse,json
from pathlib import Path
from .classifier import Classifier,load_dataset
from .retrieval import BM25Index,load_knowledge
ROOT=Path(__file__).resolve().parents[1]
def plan(ticket):
    if not isinstance(ticket,str) or not 1<=len(ticket.strip())<=2000:raise ValueError("Text length: 1–2000")
    category=Classifier(load_dataset(ROOT/"examples/train.json")).predict(ticket)
    sources=BM25Index(load_knowledge(ROOT/"knowledge/runbooks.json")).answer(ticket)
    steps=[{"stage":"qualification","status":"proposed","task":"Confirmer le périmètre, l'impact et l'urgence."},
           {"stage":"orientation","status":"proposed","task":"Valider l'équipe responsable." if category["label"]!="ABSTAIN" else "Demander une qualification manuelle."},
           {"stage":"documentation","status":"proposed","task":"Vérifier les sources avant toute intervention." if sources["found"] else "Solliciter un spécialiste."},
           {"stage":"validation","status":"waiting_for_human","task":"Un opérateur habilité décide des actions."}]
    return {"brand":"pinkred","author":"Redha Ferdi","classification":category,"knowledge":sources,"plan":steps,"actions_executed":False,"approval_required":True}
def main():
    p=argparse.ArgumentParser(description="pinkred supervised IT workflow");p.add_argument("ticket");a=p.parse_args()
    print(json.dumps(plan(a.ticket),ensure_ascii=False,indent=2))
if __name__=="__main__":main()
