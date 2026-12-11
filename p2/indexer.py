"""Index ChromaDB de la cible : même discipline qu'IoC.

TODO : reprendre tel quel le p1 d'Inception-of-Context (chunker ast, hash, upsert/delete
incrémental, watcher avec fallback polling). Exigences ajoutées ici :
  - l'index persiste entre deux redémarrages et n'est JAMAIS reconstruit de zéro au démarrage
  - le dossier .git de la cible est exclu
"""
from __future__ import annotations

from functools import lru_cache

import chromadb
from chromadb.utils import embedding_functions

from agent import settings


@lru_cache(maxsize=1)
def get_collection():
    client = chromadb.PersistentClient(path=str(settings.CHROMA_DIR))
    ef = embedding_functions.DefaultEmbeddingFunction()   # all-MiniLM-L6-v2 (ONNX), local
    return client.get_or_create_collection(
        settings.COLLECTION, embedding_function=ef, metadata={"hnsw:space": "cosine"}
    )


def retrieve(query: str, k: int = 5) -> list[dict]:
    """TODO : top-k chunks + score de similarité."""
    raise NotImplementedError


def symbols() -> dict[str, list[str]]:
    """TODO : {path: [symboles]} depuis les métadonnées, pour le pré-filtrage de l'Analyst."""
    raise NotImplementedError
