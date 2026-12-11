"""Opérations Git sur le repo de la cible. Le rollback passe par Git, jamais par un patch inverse."""
from __future__ import annotations

import subprocess
from pathlib import Path


def git(root: Path, *args: str) -> str:
    out = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True)
    return out.stdout.strip()


def head(root: Path) -> str:
    return git(root, "rev-parse", "HEAD")


def prepare_branch(root: Path, branch: str) -> str:
    """TODO : noter le hash pré-loop, puis checkout -B branch depuis ce hash. Renvoie le hash."""
    raise NotImplementedError


def commit(root: Path, files: list[str], message: str) -> str:
    """TODO : add des fichiers du patch + commit, renvoie le hash."""
    raise NotImplementedError


def rewind(root: Path, branch: str, pre_loop_hash: str) -> None:
    """TODO : ramener la branche et le working tree sur pre_loop_hash (reset --hard + clean si besoin).
    Après ça, working tree == révision pré-loop, octet pour octet."""
    raise NotImplementedError
