# pinkred AI Lab

<!-- pinkred:identity:start -->
**pinkred AI & AIOps Lab — Redha Ferdi**

*Infrastructure IT & IA appliquée · Architecture de solutions et gouvernance*
<!-- pinkred:identity:end -->

![Emblème pinkred](assets/pinkred.webp)

**Artificial intelligence for IT infrastructure, operations & cybersecurity**  
Redha Ferdi · Brand: **pinkred** · Version 3.0.0

Portfolio de laboratoires reproductibles, en Python, sur données synthétiques. Chaque dossier peut être téléchargé et exécuté indépendamment (aucune dépendance Python externe). Les modules sont volontairement copiés pour permettre cette autonomie.

## Projets
| Projet | Description | Statut |
|---|---|---|
| [pinkred-it-classifier](pinkred-it-classifier/) | Naive Bayes, classification et abstention | CLI fonctionnelle |
| [pinkred-knowledge-rag](pinkred-knowledge-rag/) | BM25, embeddings Ollama et RAG local | CLI ; Ollama facultatif |
| [pinkred-aiops](pinkred-aiops/) | Assistant intégré ITSM, triage et recherche | Interface web locale |
| [pinkred-ai-agents](pinkred-ai-agents/) | Plan de triage avec revue humaine | Prototype de workflow déterministe |
| [pinkred-ai-governance](pinkred-ai-governance/) | Risques, sécurité, confidentialité et prompts | Documentation |

## Démonstration
[Exemple de rapport de triage JSON](pinkred-aiops/examples/triage-result.json) · [Démarrer l’interface AIOps](pinkred-aiops/README.md).

## Architecture
```mermaid
flowchart TD
 A[pinkred AI Lab] --> B[IT Classifier]
 A --> C[Knowledge RAG]
 A --> D[AIOps]
 A --> E[Supervised workflow]
 A --> F[Governance]
 B -. composants intégrés .-> D
 C -. composants intégrés .-> D
```

## Démarrage
Ouvrir le README d'un projet et suivre ses commandes. Pour l'interface :
```bash
cd pinkred-aiops
python -m aitools.webapp
```
Puis http://127.0.0.1:8766.

## Confidentialité
Les données sont fictives. Aucun audit client ni déploiement de production revendiqué. Aucun appel réseau externe par défaut. Ollama requiert une installation indépendante et une vérification des flux. Les opérations restent soumises à validation humaine. Les résultats d'évaluation sont des démonstrations sur petits jeux synthétiques, pas des benchmarks professionnels. Les tests Ollama utilisent des simulations.

## Auteur
Redha Ferdi — Infrastructure IT & Operations · Cybersecurity · AI  
Brand: **pinkred** · [GitHub](https://github.com/redha-ferdi)

Résultats et limites documentés. Aucune licence open source n'est accordée explicitement dans cette archive ; choisir une licence selon le mode de distribution souhaité avant rediffusion.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi — Infrastructure & Operations / IT Architecture / Cybersecurity**

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
