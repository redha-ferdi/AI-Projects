# pinkred · IT Incident Classifier

<!-- pinkred:identity:start -->
**pinkred AI & AIOps Lab — Redha Ferdi**

*Infrastructure IT & IA appliquée · Architecture de solutions et gouvernance — Classification des incidents par Naive Bayes*
<!-- pinkred:identity:end -->

![pinkred — emblème cyber](assets/pinkred.webp)

**Brand: pinkred · Redha Ferdi · v3.0.0**

Classificateur autonome Naive Bayes multinomial, lissage de Laplace, 4 catégories (Réseau, Infrastructure, Sécurité, Applicatif) et abstention. Scores non calibrés.

```mermaid
flowchart LR
 A[Ticket] --> B[Tokenisation]
 B --> C[Naive Bayes]
 C --> D{Seuils}
 D --> E[Catégorie proposée]
 D --> F[Abstention]
```

## Démarrage
Python 3.10+ ; aucune dépendance externe. Depuis ce dossier :
```bash
python -m aitools classify "VPN tunnel réseau"
python -m aitools evaluate
python -m aitools evaluate --challenge
python -m unittest discover -s tests -v
```

48 tickets fictifs d'entraînement ; jeux de 10 et 20 cas synthétiques séparés. Résultats : 10/10 et 20/20 avec 80 % de couverture ; les abstentions attendues comptent comme correctes. Pas de performance de production démontrée. Les rapports JSON sont dans [examples](examples/).


---
Démonstrateur pédagogique. Données fictives uniquement. Redha Ferdi · pinkred · 2026.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
