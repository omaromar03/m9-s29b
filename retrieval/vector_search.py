from __future__ import annotations

from sentence_transformers import SentenceTransformer

from .embed import embed_text


def vector_candidates(
    driver,
    embedder: SentenceTransformer,
    query: str,
    k: int = 10,
) -> list[dict]:
    qvec = embed_text(embedder, query)

    cypher = """
    CALL db.index.vector.queryNodes('recipe_descriptions', $k, $vector)
    YIELD node, score
    RETURN
        node.id AS recipe_id,
        node.name AS name,
        score
    ORDER BY score DESC
    """

    with driver.session() as session:
        result = session.run(cypher, k=k, vector=qvec)

        return [
            {
                "recipe_id": record["recipe_id"],
                "name": record["name"],
                "score": record["score"],
            }
            for record in result
        ]
    