# pinkred · AIOps Incident Assistant

<!-- pinkred:identity:start -->
**pinkred AI & AIOps Lab — Redha Ferdi**

*Infrastructure IT & IA appliquée · Architecture de solutions et gouvernance — AIOps · Assistance à l’exploitation et incidents IT*
<!-- pinkred:identity:end -->

![pinkred — emblème cyber](assets/pinkred.webp)

**Brand: pinkred · Redha Ferdi · v3.0.0**

Application intégrée avec interface web locale. Naive Bayes, BM25, recherche hybride avec embeddings et synthèse Ollama facultatives. Export JSON signé par les métadonnées de marque. L'assistant ne remédie jamais automatiquement.

[Exemple JSON de triage reproductible](examples/triage-result.json). Une capture de l’interface reste à réaliser après ouverture dans un navigateur.

```mermaid
flowchart LR
 A[Ticket IT] --> B[Classifier]
 A --> C[Document retrieval]
 B --> D[Interface locale]
 C --> D
 C -. option .-> E[Ollama]
 E --> D
 D --> F[Validation humaine]
```

## Démarrage
Python 3.10+ ; depuis ce dossier :
```bash
python -m aitools.webapp
```
Ouvrir http://127.0.0.1:8766. Windows : launch.bat. Ctrl+C pour arrêter. Autre port : `python -m aitools.webapp --port 8767`.

```bash
python -m aitools triage "VPN tunnel réseau"
python -m aitools classify "alerte EDR malware suspect"
python -m aitools ask "sauvegarde restauration"
python -m unittest discover -s tests -v
```
L'interface propose les options embeddings et génération ; saisir les noms des modèles installés. Ne pas exposer le serveur sur Internet : pas d'authentification multi-utilisateur, pas d'audit sécurisé. Documentation complémentaire : [Knowledge Assistant](../pinkred-knowledge-rag/README.md). Les modules intégrés sont des copies autonomes des composants ; la CI vérifie leur comportement, sans dépendance entre dossiers à l'exécution.


---
Démonstrateur pédagogique. Données fictives uniquement. Redha Ferdi · pinkred · 2026.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
