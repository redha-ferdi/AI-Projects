# Gouvernance et qualification d'un assistant IA interne

## Cas d'usage et frontières

Le démonstrateur propose des catégories de tickets et des documents de référence. Aucun accès aux systèmes métiers, aucun connecteur de messagerie, aucune exécution shell et aucun droit de remédiation. Les utilisateurs restent responsables du contexte et de la décision.

| Risque | Mesure proposée | Vérification |
|---|---|---|
| Exposition de données confidentielles | Base locale fictive, minimisation, contrôle des droits | Revue des documents et accès |
| Hallucinations | Extraits cités, abstention et validation humaine | Évaluation de la fidélité aux sources |
| Injection de prompt | Sources considérées comme données, aucun outil ou exécution | Jeux de tests adversariaux et revue |
| Mauvaise catégorie | Seuil de confiance et marge, revue du triage | Jeu de référence annoté et suivi des erreurs |
| Dérive du corpus | Versionnement, propriétaire et date de revue | Tests de non-régression |
| Utilisation d'un service externe | Pas de cloud par défaut ; endpoint local fixe en option | Vérifier le modèle, la configuration et toute télémétrie |

Un endpoint loopback ne suffit pas à garantir la confidentialité : un serveur local peut être configuré pour relayer des requêtes à un service distant. Avant toute donnée réelle, vérifier configuration réseau, runtime, modèle et politique de conservation. Ce prototype ne traite pas de données de santé, de CV privés ou de secrets.

## Évaluation

- Classification : jeu de données synthétique distinct de l'entraînement, exactitude et abstentions ; le modèle n'est pas calibré.
- Recherche : pertinence des documents retournés ; mots-clés hors corpus ou couverture lexicale inférieure à la moitié des termes → abstention. Ce seuil est une heuristique, non une garantie de pertinence.
- Génération : exactitude par rapport aux extraits, citations valides, refus hors périmètre, résistance à l'injection ; validation humaine indispensable.
- Performance : latence, disponibilité et consommation à mesurer sur l'environnement cible.
- Déploiement : journaliser les versions et résultats sans données sensibles, pilotage des écarts et plan de retour arrière.

Ni un score de démonstration ni des citations syntaxiquement valides ne permettent d'attester la conformité ou la fiabilité d'une IA de production.

---
Redha Ferdi · Brand: **pinkred** · 2026
