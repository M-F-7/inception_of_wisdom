"""Réglages d'environnement (infra). Les réglages de comportement sont dans iow.config.yml."""
import os
from pathlib import Path

TARGET_DIR = Path(os.getenv("TARGET_DIR", "./workspace/target")).resolve()
CHROMA_DIR = Path(os.getenv("CHROMA_DIR", "./.chroma")).resolve()
COLLECTION = os.getenv("COLLECTION", "iow")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
MODEL = os.getenv("MODEL", "qwen2.5-coder:3b")
CONFIG_PATH = TARGET_DIR / "iow.config.yml"
