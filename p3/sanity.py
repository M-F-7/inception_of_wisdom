"""Patch {summary, files:[{path, op, content}]} et sanity checks (repris d'IoC)."""
from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import BaseModel

MAX_FILES = 3
MAX_SHRINK = 0.60


class FileChange(BaseModel):
    path: str
    op: Literal["create", "modify", "delete"]
    content: str = ""


class Patch(BaseModel):
    summary: str
    files: list[FileChange]


def check(patch: Patch, root: Path) -> list[str]:
    """TODO (refus durs) : plus de 3 fichiers, fichier non vide remplacé par un placeholder,
    réduction de plus de 60 %, marqueurs de retrieval dans le contenu.
    Reprends sanity.py d'IoC, qui couvre déjà tout ça."""
    raise NotImplementedError
