import networkx as nx

from knowledgehub.knowledge.extractor import extract_relationships


def build_graph(documents):

    graph = nx.MultiDiGraph()

    for doc in documents:

        metadata = doc.metadata

        document_id = metadata.get("document_id")

        if not document_id:
            continue

        relationships = extract_relationships(
            doc.page_content,
            document_id
        )

        for relationship in relationships:

            source = relationship["source"]
            target = relationship["target"]

            graph.add_node(source)
            graph.add_node(target)

            existing = any(
    data.get("relation") == relationship["relation"]
    and data.get("document_id") == document_id
    for data in graph.get_edge_data(source, target, default={}).values()
)

            if not existing:
              graph.add_edge(
        source,
        target,
        relation=relationship["relation"],
        document_id=document_id,
        page=metadata.get("page"),
        section=metadata.get("section")
    )

    return graph


def get_direct_relationships(graph, entity):

    if entity not in graph:
        return []

    relationships = []

    for _, target, data in graph.out_edges(
        entity,
        data=True
    ):

        relationships.append({
            "source": entity,
            "target": target,
            **data
        })

    return relationships


def get_two_hop_relationships(graph, entity):

    if entity not in graph:
        return []

    relationships = []

    for _, intermediate, first_data in graph.out_edges(
        entity,
        data=True
    ):

        for _, target, second_data in graph.out_edges(
            intermediate,
            data=True
        ):

            relationships.append({
                "source": entity,
                "intermediate": intermediate,
                "target": target,
                "first_relation": first_data["relation"],
                "second_relation": second_data["relation"],
                "first_document": first_data["document_id"],
                "second_document": second_data["document_id"]
            })

    return relationships