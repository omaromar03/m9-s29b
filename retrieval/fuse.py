from __future__ import annotations


STRUCTURAL_BOOST_PER_FIELD = 0.1


def fuse(
    vector_results: list[dict],
    contexts: dict[str, dict],
) -> list[dict]:
    fused = []

    for item in vector_results:
        recipe_id = item["recipe_id"]
        context = contexts.get(recipe_id, {})

        final_score = item["score"]

        if context.get("cuisine"):
            final_score += STRUCTURAL_BOOST_PER_FIELD

        if context.get("author"):
            final_score += STRUCTURAL_BOOST_PER_FIELD

        if context.get("ingredients"):
            final_score += STRUCTURAL_BOOST_PER_FIELD

        fused.append({
            "recipe_id": recipe_id,
            "name": item["name"],
            "score": final_score,
            "context": context,
        })

    fused.sort(key=lambda x: x["score"], reverse=True)

    return fused
