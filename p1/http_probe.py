"""Côté HTTP : sonde la surface publique de la cible."""
from __future__ import annotations

import asyncio


def classify(status_code: int | None, error: Exception | None) -> str:
    """Signal fort ou faible :
        connection refused, timeout, 5xx  -> "crash"       (la boucle peut agir seule)
        4xx                               -> "suggestion"  (affichée, jamais patchée seule)
        2xx / 3xx                         -> "ok"
    TODO
    """
    raise NotImplementedError


async def probe_loop(urls: list[str], interval_s: float, timeout_s: float, out: asyncio.Queue) -> None:
    """TODO : httpx.AsyncClient, une sonde par URL toutes les interval_s, events -> out."""
    raise NotImplementedError
