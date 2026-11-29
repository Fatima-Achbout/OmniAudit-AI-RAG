"""One-time setup: download the embedding model into a local cache (needs network).

Usage: python scripts/setup_embedding_model.py [cache_dir]
After this, the service runs offline with EMBEDDING_CACHE_DIR=<cache_dir>.
"""
import sys
from pathlib import Path

from fastembed import TextEmbedding

NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
cache = Path(sys.argv[1] if len(sys.argv) > 1 else ".model-cache").resolve()
cache.mkdir(parents=True, exist_ok=True)

supported = [m["model"] for m in TextEmbedding.list_supported_models()]
print("supported by fastembed:", NAME in supported)
if NAME not in supported:
    sys.exit("model not supported by this fastembed version")
model = TextEmbedding(model_name=NAME, cache_dir=str(cache))
vec = list(model.embed(["Les factures sont payables a 45 jours."]))[0]
print("cache:", cache)
print("dim:", len(vec))
