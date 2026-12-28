# Project: pinkred-aiops
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

import argparse
import json
from pathlib import Path
from .classifier import Classifier,load_dataset,evaluate
from .retrieval import load_knowledge,answer
from .local_llm import generate

ROOT=Path(__file__).resolve().parents[1]
def main(argv=None):
    p=argparse.ArgumentParser(description="Local AI portfolio demonstrations")
    sub=p.add_subparsers(dest="command",required=True)
    for name in ("classify","ask","triage"):
        s=sub.add_parser(name);s.add_argument("text")
        if name=="ask":s.add_argument("--model")
    sub.add_parser("evaluate").add_argument("--challenge",action="store_true")
    for s in sub.choices.values():s.add_argument("--output",type=Path)
    a=p.parse_args(argv)
    try:
        if a.output and a.output.exists():raise ValueError("Output already exists")
        if a.command!="evaluate" and (not a.text.strip() or len(a.text)>2000):raise ValueError("Text must contain 1–2000 characters")
        if a.command in {"classify","triage","evaluate"}:
            model=Classifier(load_dataset(ROOT/"examples/train.json"))
        if a.command=="classify":result=model.predict(a.text)
        elif a.command=="evaluate":result=evaluate(model,load_dataset(ROOT/("examples/challenge.json" if a.challenge else "examples/eval.json"),True))
        else:
            result=answer(a.text,load_knowledge(ROOT/"knowledge/runbooks.json"))
            if a.command=="triage":
                result={"mode":"supervised_triage","classification":model.predict(a.text),"knowledge":result,
                        "next_step":"Faire valider catégorie, impact, urgence et procédure par le responsable.",
                        "actions_executed":False}
            elif a.model and result["found"]:
                result["generation"]=generate(a.text,result["sources"],a.model)
                result["mode"]="rag_local"
        result={"brand":"pinkred","author":"Redha Ferdi",**result}
        text=json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+"\n"
        if a.output:
            with a.output.open("x",encoding="utf-8") as file:file.write(text)
        else:print(text,end="")
    except (OSError,ValueError) as exc:p.exit(2,f"Error: {exc}\n")
    return 0

if __name__=="__main__":raise SystemExit(main())
