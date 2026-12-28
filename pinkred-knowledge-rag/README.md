# pinkred · Knowledge Assistant RAG

<!-- pinkred:identity:start -->
**pinkred AI & AIOps Lab — Redha Ferdi**

*Infrastructure IT & IA appliquée · Architecture de solutions et gouvernance — Recherche documentaire BM25, RAG et Ollama*
<!-- pinkred:identity:end -->

![pinkred — emblème cyber](assets/pinkred.webp)

**Brand: pinkred · Redha Ferdi · v3.0.0**

Assistant documentaire autonome sur 13 procédures fictives. BM25 fonctionne hors ligne ; les embeddings Ollama facultatifs permettent une recherche sémantique et une fusion de classements RRF. Le modèle génératif facultatif produit une synthèse avec identifiants de sources.

```mermaid
flowchart LR
 A[Question] --> B[BM25 local]
 A -. option .-> C[Embeddings Ollama]
 B --> D[Sources]
 C --> D
 D -. option .-> E[Ollama génération]
 D --> F[Revue humaine]
 E --> F
```

## Démarrage
Python 3.10+. Depuis ce dossier :
```bash
python -m aitools "sauvegarde restauration"
python -m aitools "sauvegarde restauration" --embedding-model embeddinggemma
python -m aitools "sauvegarde restauration" --embedding-model embeddinggemma --model llama3.2
python -m unittest discover -s tests -v
```
Les noms de modèles sont des exemples : Ollama et les modèles doivent être installés séparément. Référence API : [Ollama embeddings](https://docs.ollama.com/capabilities/embeddings). Les requêtes utilisent exclusivement 127.0.0.1:11434, sans proxy ni redirection. Vérifier que le serveur ne relaie pas au cloud. Le mode embeddings transmet au serveur local la question et l'ensemble du corpus. En cas d'échec, retour BM25 ; en l'absence de source, pas de génération. Similarité minimale 0,52 expérimentale, sans validation sur un corpus réel. Pas de base vectorielle persistante. Modèles réels non testés, réponses simulées dans les tests.

## Documents
Le corpus JSON est dans [knowledge/runbooks.json](knowledge/runbooks.json). Pour un autre corpus local, utiliser `--knowledge chemin.json` avec le même schéma : liste d'objets id, title, text. Pas de recherche Internet, ni import PDF automatique. Les identifiants de citations sont vérifiés, pas la fidélité factuelle.


---
Démonstrateur pédagogique. Données fictives uniquement. Redha Ferdi · pinkred · 2026.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
