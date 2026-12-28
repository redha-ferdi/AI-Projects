# Prompt design et agent supervisé

## Prompt de référence
Le message système définit un rôle d'assistant documentaire, la limitation aux extraits fournis et une sortie JSON avec answer et citations. La question et les extraits sont transmis comme données JSON distinctes dans le prompt. Un schéma de sortie strict vérifie les identifiants de citations déjà récupérés.

La séparation syntaxique et le prompt ne constituent pas une barrière de sécurité contre une injection. Le LLM ne reçoit aucun outil d'exécution ou accès à un système ; sa sortie est considérée non fiable, à vérifier humainement.

## Orchestration
1. Le ticket est reçu comme texte.
2. Naive Bayes propose une catégorie ou s'abstient.
3. BM25 récupère des extraits par correspondance lexicale.
4. L'orchestrateur combine les deux résultats et exige une revue humaine.
5. Le mode optionnel RAG propose un texte avec citations, sans action ni accès supplémentaire.

Ce n'est pas un agent autonome ou un système multi-agent. Un déploiement réel devrait ajouter identité, autorisation, audit, limites de coût et de débit, politique de données, évaluation métier et contrôle des actions.

Référence API facultative : [Ollama generate](https://docs.ollama.com/api/generate).

---
Redha Ferdi · Brand: **pinkred** · 2026
