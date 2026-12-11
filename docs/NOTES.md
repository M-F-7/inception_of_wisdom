# Journal de décisions (base du README et préparation de la défense)

Pour chaque décision : **problème → choix → alternatives écartées → pourquoi**.

## P1 : Observer
- Signaux forts et faibles (et pourquoi un 4xx n'est jamais patché seul) :
- Signature de crash et déduplication :
- Détection d'une restart loop :
- Résilience (conteneur absent, daemon Docker déconnecté) :
- Modèle de confiance de `docker.sock` :

## P2 : Analyst
- Extraction d'identifiants depuis le traceback :
- Pré-filtrage par l'index avant le LLM (« choisir, pas inventer ») :
- Mode d'échec explicite :

## P3 : Wisdom Loop
- Machine à états d'un heal :
- Chaque garde-fou et le scénario qu'il empêche :
  - single-flight :
  - cooldown par signature :
  - rate limit horaire :
  - plafond à vie :
  - kill-switch :
- Critère « guéri » (grace period, aucun nouveau crash) :
- Rollback Git plutôt que patch inverse :
- Permissions UID sur les volumes partagés :

## Scénarios de démo
1. `make break BUG=missing_import` → détection, diagnostic `app.py`, patch, commit, restart, guéri.
2. `make break BUG=bad_env` → patch du code (valeur par défaut) ou échec propre.
3. `make break BUG=syntax_error` → guéri.
4. Bug non réparable → 3 tentatives, rewind au hash pré-loop, cible relancée sur le code d'origine.
5. GET d'une route inexistante → suggestion affichée, aucun heal.
6. Kill-switch ON + nouveau bug → heal refusé, raison affichée.
7. Même crash deux fois de suite → bloqué par le cooldown.
