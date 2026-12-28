# Project: pinkred-knowledge-rag
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

import re
import unicodedata

STOP=set("a au aux de des du d et en est il ils je la le les l leur leurs me mon ne nos notre nous on ou par pas pour qu que quel quelle quels quelles qui sa se ses son sur un une vos votre vous y ce ces cette comment quoi verifier faire faut quelle peut etre avec dans plus tout".split())

def tokens(value):
    if not isinstance(value,str): raise ValueError("Text must be a string")
    plain="".join(x for x in unicodedata.normalize("NFKD",value.lower()) if not unicodedata.combining(x))
    return [t for t in re.findall(r"[a-z0-9]+",plain) if len(t)>1 and t not in STOP]
