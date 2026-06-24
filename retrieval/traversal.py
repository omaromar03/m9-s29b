from __future__ import annotations


def expand_context(driver, recipe_id: str) -> dict:
    cypher = """
    MATCH (r:Recipe {id: $id})
    OPTIONAL MATCH (r)-[:OF_CUISINE]->(c:Cuisine)
    OPTIONAL MATCH (r)-[:BY_AUTHOR]->(a:Author)
    OPTIONAL MATCH (r)-[:USES_INGREDIENT]->(i:Ingredient)
    RETURN
        c.name AS cuisine,
        a.name AS author,
        collect(DISTINCT i.name) AS ingredients
    """

    with driver.session() as session:
        record = session.run(cypher, id=recipe_id).single()

    ingredients = sorted(
        [item for item in record["ingredients"] if item is not None]
    )

    return {
        "cuisine": record["cuisine"],
        "author": record["author"],
        "ingredients": ingredients,
    }
