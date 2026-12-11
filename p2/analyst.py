"""Analyst : crash event -> diagnostic structuré. Le modèle CHOISIT, il n'invente pas."""
from __future__ import annotations

from pydantic import BaseModel

from p1.events import Event


class Diagnosis(BaseModel):
    summary: str
    files: list[str]          # chemins qui DOIVENT exister dans l'index
    reason: str = ""


class DiagnosisFailed(Exception):
    """Mode d'échec explicite : pas de fichier suspect ou résumé vide. Le pipeline ne devine pas."""


def extract_identifiers(log_excerpt: str) -> dict:
    """TODO : depuis le traceback, extraire chemins (File "/srv/app/app.py", line N),
    noms (NameError: name 'os'...), variables d'env (KeyError: 'APP_GREETING')."""
    raise NotImplementedError


def candidate_files(event: Event) -> list[str]:
    """TODO : identifiants du log croisés avec indexer.symbols() + retrieval,
    pour ne donner au modèle qu'une courte liste de candidats réels."""
    raise NotImplementedError


def diagnose(event: Event) -> Diagnosis:
    """TODO :
      - candidats + chunks pertinents -> prompt « choisis parmi ces fichiers »
      - llm (json_mode) -> Diagnosis
      - filtrer les files absents de l'index ; liste vide ou summary vide -> DiagnosisFailed
      - chemin conteneur (/srv/app/app.py) <-> chemin relatif à l'index (app.py)
    """
    raise NotImplementedError
