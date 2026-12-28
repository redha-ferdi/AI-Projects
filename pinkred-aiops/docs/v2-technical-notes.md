# V2 — choix techniques et critères de recette

- **Classification.** Naive Bayes multinomial en espace logarithmique, lissage de Laplace alpha=1, score relatif normalisé sur les quatre classes. Abstention si couverture lexicale < 30 %, score maximal < 0,58 ou marge < 0,18. Les contributions indiquent l'écart de log-vraisemblance par terme vis-à-vis du deuxième candidat ; elles ne constituent pas une explication causale. Les scores ne sont pas calibrés.
- **Recherche.** Index BM25 pré-calculé, k1=1,2, b=0,75. La couverture lexicale minimale est de 50 % des termes significatifs uniques de la requête ; les résultats sont triés par score, puis par ID. Ce score n'est pas une probabilité ni une mesure sémantique.
- **RAG.** Sources sélectionnées par BM25 ; l'option Ollama transmet explicitement la question et les extraits limités. Aucun modèle n'est téléchargé. Validation du format JSON et des identifiants de citations. L'interface conserve les extraits si le serveur est indisponible ou si la sortie est invalide. Vérification humaine nécessaire.
- **Sécurité.** Serveur exclusivement sur loopback, contrôle de Host/Origin et en-tête applicatif, corps JSON borné, aucune persistance des tickets, aucune action de remédiation, CSP et échappement des données affichées. Ne pas publier le serveur HTTP en production.
- **Vérification.** Tests unitaires et HTTP locaux, scénarios d'abstention et RAG simulé. Le navigateur graphique et un runtime Ollama réel n'ont pas été disponibles lors de cette livraison : recette visuelle et validation d'un modèle local sont à faire sur le poste cible.

## Recette utilisateur

1. Lancer l'interface avec `python -m aitools.webapp`.
2. Cliquer sur les exemples VPN, EDR, sauvegarde et API. Observer le score relatif, les termes et les sources.
3. Choisir « Hors périmètre » : l'assistant doit s'abstenir et ne présenter aucune source pour l'exemple fourni.
4. Activer Ollama uniquement après validation du modèle local ; tester un cas avec serveur arrêté et un cas avec serveur fonctionnel.
5. Exporter le résultat de démonstration en JSON ; vérifier les références et l'absence de secrets.

---
Redha Ferdi · Brand: **pinkred** · 2026
