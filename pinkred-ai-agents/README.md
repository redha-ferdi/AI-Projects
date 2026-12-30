# pinkred · AI Agents — supervised workflow

**pinkred AI & AIOps Lab — Redha Ferdi**

*Infrastructure IT & IA appliquée · Architecture de solutions et gouvernance — Agents IA supervisés et automatisation IT*

![pinkred — emblème cyber](assets/pinkred.webp)

**Brand: pinkred · Redha Ferdi · v3.0.0**

Prototype de planification supervisée. Ce workflow déterministe propose des étapes de qualification, orientation, consultation documentaire et validation humaine. Il ne s'agit pas d'un agent LLM autonome ; aucune commande, modification de ticket ni connexion SI.

```mermaid
flowchart LR
 A[Ticket] --> B[Qualification]
 B --> C[Orientation]
 C --> D[Documentation]
 D --> E[Approbation humaine]
```

Python 3.10+, depuis ce dossier :
```bash
python -m aitools "VPN tunnel réseau"
python -m unittest discover -s tests -v
```
Le résultat JSON contient le classement, les sources et un plan avec états proposés. L'approbation est à réaliser hors du prototype.

---
Démonstrateur pédagogique. Données fictives uniquement. Redha Ferdi · pinkred · 2026.

**Redha Ferdi | pinkred**
