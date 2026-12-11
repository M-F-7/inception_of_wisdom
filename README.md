# Inception-of-Wisdom (IoW)

Agent d'auto-réparation 100 % local. Il observe un service Docker (P1), diagnostique le fichier fautif (P2), puis patche, commit, redémarre et vérifie, avec un rollback Git en cas d'échec (P3).

## Lancer

```sh
cp .env.example .env               # optionnel : changer de modèle (< 3B)
make up                            # crée workspace/target, lance Ollama + agent + cible
open http://localhost:8000         # dashboard de l'agent
make break BUG=missing_import      # plante un bug (missing_import | bad_env | syntax_error)
```

| Commande | Effet |
|---|---|
| `make up` / `make down` | démarre / arrête la stack |
| `make break BUG=…` | remplace `app.py` par un fichier de `bugs/`, commit, redémarre la cible |
| `make reset-target` | repart d'une cible saine |
| `make logs` / `make shell` | logs / shell dans l'agent |
| `make clean` / `make fclean` | supprime l'index / supprime tout |

Pour la défense, réduis `loop.grace_period_s` dans `workspace/target/iow.config.yml`.

## Architecture

```
iow-target (Flask, code monté depuis workspace/target, repo Git autonome)
   ▲ restart                       │ logs, events, sondes HTTP
   │                               ▼
agent ── p1 Observer ── crash events dédupliqués
          p2 Analyst  ── index Chroma de la cible + Ollama → {summary, files}
          p3 Loop     ── guards → patch JSON → sanity → apply → commit (iow/auto-heal)
                         → restart → grace period → guéri | retry (×3) | rewind au hash pré-loop
```

| Dossier | Contenu |
|---|---|
| `agent/` | app FastAPI, settings, chargement de `iow.config.yml` |
| `p1/` | `events.py` (dédup), `docker_watch.py`, `http_probe.py` |
| `p2/` | `indexer.py` (repris d'IoC), `analyst.py`, `llm.py` |
| `p3/` | `guards.py`, `sanity.py`, `git_ops.py`, `loop.py` |
| `target-template/` | service cible sain, copié dans `workspace/target` par `make setup` |
| `bugs/` | variantes cassées de `app.py` |

## Notes

- `workspace/` est ignoré par le repo : c'est le repo Git de la cible, sur lequel l'agent commit.
- L'agent monte `/var/run/docker.sock`, ce qui donne un accès équivalent root à l'hôte. Ne pousse pas l'image sur un registry public.
- L'agent tourne sous ton UID (`HOST_UID`), avec le groupe du socket Docker (`DOCKER_GID`, mis à 0 automatiquement sur Mac).
- **Mac** : Ollama dans Docker tourne sur CPU. Pour le GPU, lance Ollama sur l'hôte et pointe `OLLAMA_HOST` vers `http://host.docker.internal:11434`.
- Ne jamais commiter : poids des modèles, modèle d'embedding, dossier Chroma.
