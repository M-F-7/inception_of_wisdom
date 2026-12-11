"""Bornes dures : un démo qui part en vrille ne doit jamais devenir une boucle."""
from __future__ import annotations

from agent.config import LoopCfg


class HealGuard:
    """TODO, chaque refus renvoie une raison lisible pour le dashboard :
      [ ] single-flight : un seul heal à la fois (asyncio.Lock, try-acquire sans attente)
      [ ] cooldown par signature de crash (cfg.cooldown_s)
      [ ] rate limit par heure (cfg.max_heals_per_hour, fenêtre glissante)
      [ ] plafond sur la vie du processus (cfg.max_heals_lifetime)
      [ ] kill-switch global (lu sur l'état de l'API, modifiable à chaud)
    """

    def __init__(self, cfg: LoopCfg) -> None:
        self.cfg = cfg

    def try_acquire(self, signature: str, kill_switch: bool) -> tuple[bool, str]:
        raise NotImplementedError

    def release(self) -> None:
        raise NotImplementedError
