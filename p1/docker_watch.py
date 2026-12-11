"""Côté conteneur : état, logs en streaming, crash events.

Le SDK docker expose events() et logs(stream=True) comme des générateurs bloquants :
enveloppe chacun dans une tâche de fond avec sa propre boucle de retry, et pousse
les événements normalisés dans une asyncio.Queue.
"""
from __future__ import annotations

import asyncio


async def watch_container(container: str, error_patterns: list[str], out: asyncio.Queue) -> None:
    """TODO :
      - docker events filtrés sur le conteneur : die (exit_code != 0) -> crash
      - restart loop : plusieurs "start"/"die" rapprochés, ou RestartCount qui monte -> crash
      - logs(stream=True, follow=True) : ligne qui matche error_patterns -> crash, avec un extrait (traceback complet)
      - le conteneur disparaît : attendre qu'il revienne, sans planter
      - le daemon se déconnecte : retry avec backoff, sans tuer l'agent
      - les générateurs bloquants passent par asyncio.to_thread ou un thread dédié
    """
    raise NotImplementedError


def recent_logs(container: str, tail: int = 200) -> list[str]:
    """TODO : pour GET /logs."""
    raise NotImplementedError
