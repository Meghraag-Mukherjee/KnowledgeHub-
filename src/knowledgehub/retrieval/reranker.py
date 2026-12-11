from functools import lru_cache

from sentence_transformers import CrossEncoder


@lru_cache(maxsize=1)
def get_reranker():
    return CrossEncoder(
        "cross-encoder/ms-marco-MiniLM-L-6-v2"
    )


def rerank_documents(query, documents, top_k=5):

    if not documents:
        return []

    model = get_reranker()

    pairs = [
        (query, doc["content"])
        for doc in documents
    ]

    scores = model.predict(pairs)

    results = []

    for doc, score in zip(documents, scores):
        results.append({
            **doc,
            "rerank_score": float(score)
        })

    results.sort(
        key=lambda x: x["rerank_score"],
        reverse=True
    )

    return results[:top_k]