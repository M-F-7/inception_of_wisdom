"""Wisdom Loop : diagnose -> patch -> apply -> commit -> restart -> observe -> (retry | rewind)."""
from __future__ import annotations

from dataclasses import dataclass, field

from p1.events import Event


@dataclass
class HealAttempt:
    n: int
    diagnosis: dict | None = None
    patch: dict | None = None
    sanity_errors: list[str] = field(default_factory=list)
    commit: str | None = None
    healthy: bool | None = None
    new_error: str = ""


@dataclass
class HealRecord:
    event_id: str
    pre_loop_hash: str = ""
    attempts: list[HealAttempt] = field(default_factory=list)
    outcome: str = "running"      # "healed" | "rolled_back" | "refused" | "diagnosis_failed"


async def heal(event: Event) -> HealRecord:
    """TODO :
      0. guards.try_acquire (sinon outcome="refused" avec la raison)
      1. pre_loop_hash = git_ops.prepare_branch
      2. pour n in 1..max_attempts :
           analyst.diagnose(event) -> prompt de patch (fichiers suspects + erreur) -> Patch
           sanity.check -> apply atomique -> git_ops.commit (message tiré du diagnostic)
           restart du conteneur -> attendre grace_period_s
           sain (en marche, pas de nouveau crash event) : outcome="healed", stop
           sinon : event = nouveau crash, on recommence
      3. échec : git_ops.rewind(pre_loop_hash) -> restart sur le code d'origine -> outcome="rolled_back"
      4. finally : guards.release
    """
    raise NotImplementedError
