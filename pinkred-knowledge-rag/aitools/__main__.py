# Project: pinkred-knowledge-rag
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

"""Standalone document assistant."""
import argparse,json
from pathlib import Path
from .retrieval import load_knowledge
from .hybrid import retrieve
from .local_llm import generate
ROOT=Path(__file__).resolve().parents[1]
def main():
    parser=argparse.ArgumentParser(description="pinkred knowledge assistant")
    parser.add_argument("question")
    parser.add_argument("--knowledge",type=Path,default=ROOT/"knowledge/runbooks.json")
    parser.add_argument("--embedding-model")
    parser.add_argument("--model")
    args=parser.parse_args()
    if not 1<=len(args.question.strip())<=2000:parser.error("Question length: 1–2000")
    result=retrieve(args.question,load_knowledge(args.knowledge),args.embedding_model)
    if args.model and result["found"]:
        try:result["generation"]=generate(args.question,result["sources"],args.model)
        except (ValueError,OSError):result["generation_error"]="Génération locale indisponible ; sources conservées."
    print(json.dumps({"brand":"pinkred","author":"Redha Ferdi",**result},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
