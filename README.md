# AI Projects — Redha Ferdi

**IT Incident Intelligence · Naive Bayes · BM25 · RAG local avec Ollama**

Assistant de triage IT de démonstration, conçu pour illustrer l'usage de l'intelligence artificielle dans les activités BUILD & RUN, l'exploitation des infrastructures et la cybersécurité. Aucun système client n'est utilisé.

## Démarrage rapide

Python 3.10+ ; bibliothèque standard uniquement.

```bash
python -m aitools.webapp
```

Ouvrir **http://127.0.0.1:8766** dans le navigateur. Le serveur écoute uniquement sur l'interface loopback. Ctrl+C pour l'arrêter. Sur Windows, il est également possible de lancer `launch.bat`. Si le port est occupé, utiliser `python -m aitools.webapp --port 8767`.

| Fonction | Démonstration |
|---|---|
| Naive Bayes multinomial | 48 tickets synthétiques, 4 catégories, lissage de Laplace, score relatif par catégorie, marge et abstention |
| BM25 | 13 procédures fictives indexées, termes correspondants, score lexical et extraits référencés |
| RAG Ollama facultatif | Synthèse à partir des sources retenues, citations contrôlées syntaxiquement, retour au mode extractif dans l'interface si le modèle échoue |
| IT Triage Assistant | Classification et recherche réunies ; export JSON et validation humaine |
| Évaluation | Matrice de confusion, couverture, précision/rappel et résultats cas par cas |

## Architecture

```mermaid
flowchart LR
    U[Ticket fictif] --> NB[Naive Bayes]
    U --> BM[BM25 local]
    NB --> V[Proposition de triage]
    BM --> V
    BM -. option explicite .-> R[Ollama local]
    R --> V
    V --> H[Validation humaine]
```

L'interface web et la CLI utilisent les mêmes modules Python. Aucun appel externe, téléchargement de modèle, compte ni dépendance réseau n'est requis en mode extractif. L'assistant n'exécute aucune commande de remédiation. Les données saisies ne sont pas persistées côté serveur ; l'utilisateur peut exporter le résultat localement.

## Ligne de commande

```bash
python -m aitools classify "Tunnel VPN indisponible et perte de connectivité"
python -m aitools ask "Comment vérifier une sauvegarde et une restauration ?"
python -m aitools triage "Alerte EDR malware suspect"
python -m aitools evaluate
python -m aitools evaluate --challenge
python -m unittest discover -s tests -v
```

### RAG local avec Ollama

Installer Ollama séparément et choisir un modèle local compatible avec le matériel disponible. Vérifier la configuration et la politique réseau du serveur, puis relever le nom exact du modèle déjà installé. Le projet ne télécharge aucun modèle et n'utilise aucun service payant par défaut.

Dans l'interface, choisir le mode **Triage** ou **Recherche documentaire**, cocher « Activer la génération RAG locale » et saisir le nom du modèle. En CLI :

```bash
python -m aitools ask "Quelle procédure pour un incident VPN ?" --model nom-du-modele-local
```

Seuls la question et les extraits retenus sont envoyés à `http://127.0.0.1:11434/api/generate`. Les identifiants explicitement marqués cloud sont refusés ; un endpoint loopback ne suffit pas à prouver que le modèle ne relaie jamais vers le cloud. La configuration Ollama doit donc être contrôlée. Sans source pertinente, aucune génération n'est lancée. Les réponses citées restent à vérifier : une citation valide n'est pas une preuve de fidélité factuelle.

Dans cette version, la génération a été contrôlée avec des réponses simulées, pas avec un modèle Ollama installé en conditions réelles.

## Résultats reproductibles

| Jeu indépendant de l'entraînement | Cas corrects | Couverture des prédictions acceptées |
|---|---:|---:|
| [Référence](examples/evaluation-result.json) | 10/10 | 80 % |
| [Challenge synthétique](examples/challenge-result.json) | 20/20 | 80 % |

Les catégories hors périmètre et ambiguës peuvent être classées en abstention. Les résultats incluent les abstentions attendues ; aucun chiffre n'est une mesure de précision en production. Ces petits jeux synthétiques sont construits pour illustrer le comportement fonctionnel, non un benchmark indépendant en entreprise.

## Structure

- `aitools/classifier.py` — modèle Naive Bayes et évaluation.
- `aitools/retrieval.py` — index BM25 et restitution des sources.
- `aitools/local_llm.py` — client Ollama facultatif.
- `aitools/webapp.py` et `aitools/web/` — serveur HTTP local et interface responsive.
- `examples/` — entraînement, jeux d'évaluation et résultats.
- `knowledge/` — base de procédures synthétiques.
- `docs/` — gouvernance IA et conception du prompt.
- `tests/` — 31 tests Python ; pipeline GitHub Actions.

## Confidentialité et limites

Démonstrateur local, non destiné à être exposé sur Internet. Il n'existe pas d'authentification multi-utilisateur ni de journal d'audit sécurisé de production. Les protections HTTP réduisent les risques de requêtes cross-origin, sans constituer un durcissement complet. Ne pas saisir de secrets, données de santé ou données clients. Les décisions et recommandations doivent être validées par un professionnel.

**Redha Ferdi — Infrastructure & Operations / IT Architecture / Cybersecurity**
