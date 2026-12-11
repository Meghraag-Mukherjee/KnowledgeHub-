from knowledgehub.knowledge.graph import (
    get_direct_relationships,
    get_two_hop_relationships
)


def graph_search(graph, entity):

    entity = entity.lower().strip()

    direct = get_direct_relationships(
        graph,
        entity
    )

    two_hop = get_two_hop_relationships(
        graph,
        entity
    )

    return {
        "entity": entity,
        "direct_relationships": direct,
        "two_hop_relationships": two_hop
    }


def answer_graph_question(graph, entity):

    results = graph_search(graph, entity)

    if (
        not results["direct_relationships"]
        and not results["two_hop_relationships"]
    ):
        return {
            "answer": "Insufficient graph evidence.",
            "relationships": [],
            "abstained": True
        }

    descriptions = []

    for relation in results["direct_relationships"]:

        descriptions.append(
            f"{relation['source']} "
            f"{relation['relation']} "
            f"{relation['target']} "
            f"(Source: {relation['document_id']})"
        )

    for relation in results["two_hop_relationships"]:

        descriptions.append(
            f"{relation['source']} "
            f"{relation['first_relation']} "
            f"{relation['intermediate']}, which "
            f"{relation['second_relation']} "
            f"{relation['target']} "
            f"(Sources: "
            f"{relation['first_document']}, "
            f"{relation['second_document']})"
        )

    return {
        "answer": "\n".join(descriptions),
        "relationships": results,
        "abstained": False
    }