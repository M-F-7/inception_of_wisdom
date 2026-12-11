"""Modèle d'événement et déduplication."""
from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Literal


@dataclass
class Event:
    kind: Literal["crash", "suggestion", "info"]
    source: Literal["container", "logs", "http"]
    signature: str          # clé de dédup et de cooldown, ex. "exit:1", "log:NameError name 'os'", "http:/health:502"
    message: str
    exit_code: int | None = None
    log_excerpt: str = ""
    id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])
    ts: float = field(default_factory=time.time)


class Deduplicator:
    """Un mauvais démarrage doit produire UN événement, pas un par seconde.
    Les suggestions (4xx) suivent la même règle sur une fenêtre plus longue."""

    def __init__(self, crash_window_s: float, suggestion_window_s: float) -> None:
        self.crash_window_s = crash_window_s
        self.suggestion_window_s = suggestion_window_s
        self._last_seen: dict[str, float] = {}

    def should_emit(self, ev: Event) -> bool:
        """TODO : fenêtre selon ev.kind, clé = (kind, signature)."""
        raise NotImplementedError


def normalize_signature(text: str) -> str:
    """TODO : retirer ce qui varie (timestamps, PID, adresses 0x..., numéros de ligne ?)
    pour que deux crashs identiques aient la même signature. À justifier dans NOTES.md."""
    raise NotImplementedError
