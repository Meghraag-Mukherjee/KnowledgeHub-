from mcp.server.fastmcp import FastMCP

from knowledgehub.tools.claims import (
    get_claim_details as claim_service
)

from knowledgehub.tools.policy import (
    lookup_policy_coverage as coverage_service
)

from knowledgehub.retrieval.dense import dense_search


mcp = FastMCP("KnowledgeHub")


@mcp.tool()
def get_claim_details(claim_id: str) -> dict:
    """
    Retrieve authoritative synthetic claim details.

    Use this tool before answering questions about
    a specific claim.

    Unknown claims return CLAIM_NOT_FOUND.
    """

    return claim_service(claim_id)


@mcp.tool()
def lookup_policy_coverage(
    policy_number: str,
    incident_date: str,
    damage_type: str
) -> dict:
    """
    Apply deterministic synthetic policy coverage rules.

    This tool checks policy validity and coverage conditions.
    It does not approve or settle claims.
    """

    return coverage_service(
        policy_number,
        incident_date,
        damage_type
    )


@mcp.tool()
def search_knowledge(
    query: str,
    source_types: list[str] | None = None,
    top_k: int = 5
) -> dict:
    """
    Retrieve cited KnowledgeHub policy and SOP passages.

    Use this tool for policy wording, evidence requirements
    and procedural questions.

    Returns source references and retrieved text.
    """

    if not query.strip():
        return {
            "ok": False,
            "error_code": "INVALID_QUERY"
        }

    if not 1 <= top_k <= 5:
        return {
            "ok": False,
            "error_code": "INVALID_TOP_K"
        }

    try:

        results = dense_search(
            query,
            top_k=top_k,
            source_types=source_types,
            role="claims_officer"
        )

    except ValueError:
        return {
            "ok": False,
            "error_code": "INVALID_FILTER"
        }

    return {
        "ok": True,
        "query": query,
        "passages": [
            {
                "chunk_id": doc["chunk_id"],
                "document_id": doc["metadata"].get("document_id"),
                "source_type": doc["metadata"].get("source_type"),
                "page": doc["metadata"].get("page"),
                "content": doc["content"]
            }
            for doc in results
        ]
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
