from __future__ import annotations

from sentence_transformers import SentenceTransformer

from .vector_search import vector_candidates
from .traversal import expand_context
from .fuse import fuse


def hybrid_retrieve(
    driver,
    embedder: SentenceTransformer,
    query: str,
    k: int = 10,
) -> list[dict]:
    candidates = vector_candidates(driver, embedder, query, k)

    contexts = {
        candidate["recipe_id"]: expand_context(driver, candidate["recipe_id"])
        for candidate in candidates
    }

    fused_results = fuse(candidates, contexts)

    return fused_results[:k]
