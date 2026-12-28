# Project: pinkred-it-classifier
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

"""Standalone incident classifier CLI."""
import argparse, json
from pathlib import Path
from .classifier import Classifier, load_dataset, evaluate
ROOT=Path(__file__).resolve().parents[1]
def main():
    parser=argparse.ArgumentParser(description="pinkred IT incident classifier")
    sub=parser.add_subparsers(dest="command",required=True)
    s=sub.add_parser("classify");s.add_argument("text")
    s=sub.add_parser("evaluate");s.add_argument("--challenge",action="store_true")
    args=parser.parse_args()
    model=Classifier(load_dataset(ROOT/"examples/train.json"))
    if args.command=="classify":
        if not 1<=len(args.text.strip())<=2000:parser.error("Text length: 1–2000")
        result=model.predict(args.text)
    else:result=evaluate(model,load_dataset(ROOT/"examples"/("challenge.json" if args.challenge else "eval.json"),True))
    print(json.dumps({"brand":"pinkred","author":"Redha Ferdi",**result},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
