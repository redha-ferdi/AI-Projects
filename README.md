# AI Projects | Redha Ferdi

IA appliquée à l'exploitation IT • Classification automatique • Recherche documentaire • RAG • Agents supervisés

Portfolio de démonstration autour de l'IA et de l'automatisation, complémentaire aux projets infrastructure, cybersécurité et Python. Les cas d'usage sont fictifs et ne sont pas des preuves d'un déploiement d'IA en production.

## Trois démonstrateurs

| Projet | Description |
|---|---|
| **IT Incident Classifier** | Modèle Naive Bayes multinomial entraîné sur un petit jeu de tickets synthétiques, avec abstention et revue humaine |
| **Local Knowledge Assistant** | Recherche documentaire BM25, restitution d'extraits et références ; génération RAG facultative avec un modèle Ollama local |
| **IT Triage Assistant** | Orchestration de la classification et de la recherche pour proposer des procédures, sans modification de système ni exécution d'action |

```mermaid
flowchart LR
  A[Ticket fictif] --> B[Classification]
  A --> C[Recherche documentaire BM25]
  B --> D[Proposition de triage]
  C --> D
  C -. option locale .-> L[Modèle LLM]
  L --> D
  D --> H[Validation humaine]
```

## Démarrer sans installation de dépendances

Python 3.10+ ; bibliothèque standard uniquement.

```bash
python -m aitools classify "Tunnel VPN indisponible et perte de connectivité"
python -m aitools ask "Comment vérifier une sauvegarde et une restauration ?"
python -m aitools triage "Alerte EDR sur un poste, événement suspect"
python -m aitools evaluate
python -m unittest discover -s tests -v
```

Le mode par défaut fonctionne intégralement hors ligne. Il ne simule pas un LLM : la classification utilise un vrai algorithme probabiliste simple et la recherche retourne des extraits de fichiers. Un document doit contenir au moins la moitié des termes significatifs de la question pour être proposé.

### Génération RAG locale facultative

Avec un serveur Ollama installé localement et un modèle local déjà téléchargé, indiquer son nom exact :

```bash
python -m aitools ask "Quelle procédure pour un incident VPN ?" --model nom-du-modele-local
```

Ce mode envoie uniquement la question et les extraits retenus au serveur Ollama sur 127.0.0.1. Ne pas utiliser un modèle distant ou des documents confidentiels dans ce démonstrateur. Le modèle doit être choisi et installé par l'utilisateur ; aucune installation ni requête payante n'est déclenchée. L'interface locale n'a pas été exécutée avec un LLM réel pendant la création du dépôt ; elle est testée à l'aide d'une réponse simulée.

## Dossiers

| Ressource | Contenu |
|---|---|
| [Knowledge base](knowledge/) | Procédures IT synthétiques et référencées |
| [Examples](examples/) | Données d'entraînement et d'évaluation séparées, résultats reproductibles |
| [AI governance](docs/ai-governance.md) | Architecture, confidentialité, limites et critères d'évaluation |
| [Prompt design](docs/prompt-design.md) | Gestion du contexte et des citations, agents supervisés |
| [Tests](tests/) | Tests de classification, recherche, abstention et validation de sortie |

Les jeux de données sont très petits et synthétiques ; les scores ne représentent pas une performance de production. Les références du mode RAG font l'objet d'un contrôle syntaxique, mais leur présence ne prouve pas l'exactitude du texte généré. Toute recommandation doit être validée par un professionnel avant action.

**Redha Ferdi — Infrastructure & Operations / IT Architecture / Cybersecurity**
