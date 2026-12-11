from langchain_core.documents import Document

from knowledgehub.ingestion.indexer import get_vectorstore
from knowledgehub.knowledge.graph import build_graph
from knowledgehub.knowledge.graph_rag import answer_graph_question


def load_knowledge_graph():

    db = get_vectorstore()

    data = db.get(
        include=["documents", "metadatas"]
    )

    documents = [
        Document(
            page_content=text,
            metadata=metadata or {}
        )
        for text, metadata in zip(
            data["documents"],
            data["metadatas"]
        )
    ]

    graph = build_graph(documents)

    return graph


def search_graph(entity: str):

    graph = load_knowledge_graph()

    return answer_graph_question(
        graph,
        entity
    )