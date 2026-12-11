"""Chargement de iow.config.yml. Tous les timings viennent d'ici : rien en dur (exigence P3)."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass
class TargetCfg:
    container: str
    probes: list[str]


@dataclass
class ObserverCfg:
    error_patterns: list[str]
    probe_interval_s: float
    probe_timeout_s: float
    crash_dedup_window_s: float
    suggestion_dedup_window_s: float


@dataclass
class LoopCfg:
    max_attempts: int
    grace_period_s: float
    cooldown_s: float
    max_heals_per_hour: int
    max_heals_lifetime: int
    kill_switch: bool
    branch: str


@dataclass
class Config:
    target: TargetCfg
    observer: ObserverCfg
    loop: LoopCfg


def load_config(path: Path) -> Config:
    raw = yaml.safe_load(path.read_text())
    return Config(
        target=TargetCfg(**raw["target"]),
        observer=ObserverCfg(**raw["observer"]),
        loop=LoopCfg(**raw["loop"]),
    )

# TODO : recharger la config quand le fichier change, pour qu'un correcteur puisse
# raccourcir grace_period_s pendant la défense sans relancer l'agent.
