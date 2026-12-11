"""Point d'entrée de l'agent : uvicorn agent.api:app"""
from __future__ import annotations

from contextlib import asynccontextmanager
from pathlib import Path

import docker
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from . import settings
from .config import Config, load_config

DASHBOARD = Path(__file__).resolve().parent.parent / "dashboard" / "index.html"


class State:
    cfg: Config
    kill_switch: bool = False


state = State()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    state.cfg = load_config(settings.CONFIG_PATH)
    state.kill_switch = state.cfg.loop.kill_switch
    # TODO P1 : lancer en tâches de fond (asyncio) :
    #   - p1.docker_watch.watch_container  (events + logs, avec retry)
    #   - p1.http_probe.probe_loop
    # TODO P2 : index Chroma de la cible (incrémental) + watcher
    # TODO P3 : consommateur des crash events -> p3.loop.heal (sous p3.guards)
    yield
    # TODO : annuler proprement les tâches


app = FastAPI(title="Inception-of-Wisdom", lifespan=lifespan)


def todo(part: str):
    raise HTTPException(status_code=501, detail=f"TODO {part}")


def target_state() -> dict:
    """État du conteneur cible. Ne doit jamais lever : l'agent survit à l'absence du daemon."""
    try:
        c = docker.from_env().containers.get(state.cfg.target.container)
        st = c.attrs["State"]
        return {"status": c.status, "exit_code": st.get("ExitCode"),
                "restart_count": c.attrs.get("RestartCount", 0), "started_at": st.get("StartedAt")}
    except docker.errors.NotFound:
        return {"status": "absent"}
    except docker.errors.DockerException as e:
        return {"status": "docker_unreachable", "error": str(e)}


@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(DASHBOARD)


@app.get("/status")
def status():
    return {
        "target": target_state(),
        "target_dir": str(settings.TARGET_DIR),
        "model": settings.MODEL,
        "kill_switch": state.kill_switch,
        "loop": vars(state.cfg.loop),
    }


class KillSwitch(BaseModel):
    enabled: bool


@app.post("/killswitch")
def killswitch(body: KillSwitch):
    """Kill-switch global : refuse tout nouveau heal."""
    state.kill_switch = body.enabled
    return {"kill_switch": state.kill_switch}


# ---------- P1 : Observer ----------
@app.get("/logs")
def logs(tail: int = 200):
    todo("P1 : dernières lignes de logs de la cible")


@app.get("/events")
def events():
    todo("P1 : SSE des événements dédupliqués (crash / suggestion)")


# ---------- P2 : Analyst ----------
class RetrieveRequest(BaseModel):
    query: str
    k: int = Field(5, ge=1, le=20)


@app.post("/retrieve")
def retrieve(req: RetrieveRequest):
    todo("P2 : top-k chunks + score")


@app.post("/diagnose/{event_id}")
def diagnose(event_id: str):
    todo("P2 : diagnostic JSON {summary, files} pour un crash event")


# ---------- P3 : Wisdom Loop ----------
@app.get("/heals")
def heals():
    todo("P3 : historique des heals (diagnostic, patch, commit, santé après restart)")
