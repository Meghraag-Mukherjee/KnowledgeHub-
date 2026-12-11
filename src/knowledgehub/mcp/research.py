from knowledgehub.mcp.adapter import call_knowledgehub_tool


async def research_claim(
    claim_id: str,
    max_tool_calls: int = 5
):

    if not 1 <= max_tool_calls <= 5:
        raise ValueError("max_tool_calls must be between 1 and 5")

    tool_calls = 0
    tool_logs = []

    async def invoke_tool(name, arguments):

        nonlocal tool_calls

        if tool_calls >= max_tool_calls:
            return {
                "ok": False,
                "error_code": "TOOL_LIMIT_REACHED"
            }

        tool_calls += 1

        result = await call_knowledgehub_tool(
            name,
            arguments
        )

        tool_logs.append({
            "tool": name,
            "arguments": arguments,
            "ok": result.get("ok", False),
            "error_code": result.get("error_code")
        })

        return result

    # 1. Retrieve authoritative claim facts
    claim_result = await invoke_tool(
        "get_claim_details",
        {"claim_id": claim_id}
    )

    if not claim_result.get("ok"):
        return {
            "ok": False,
            "error_code": claim_result.get("error_code"),
            "tool_calls": tool_calls,
            "tool_logs": tool_logs
        }

    claim = claim_result["claim"]

    # 2. Retrieve up to five knowledge passages
    knowledge_result = await invoke_tool(
        "search_knowledge",
        {
            "query": (
                f"Motor insurance coverage and SOP evidence "
                f"requirements for {claim['damage_type']} damage"
            ),
            "source_types": ["policy", "sop"],
            "top_k": 5
        }
    )

    if not knowledge_result.get("ok"):
        return {
            "ok": False,
            "error_code": knowledge_result.get("error_code"),
            "tool_calls": tool_calls,
            "tool_logs": tool_logs
        }

    passages = knowledge_result.get("passages", [])[:5]

    # 3. Apply deterministic policy rules
    coverage_result = await invoke_tool(
        "lookup_policy_coverage",
        {
            "policy_number": claim["policy_number"],
            "incident_date": claim["incident_date"],
            "damage_type": claim["damage_type"]
        }
    )

    if not coverage_result.get("ok"):
        return {
            "ok": False,
            "error_code": coverage_result.get("error_code"),
            "tool_calls": tool_calls,
            "tool_logs": tool_logs
        }

    # 4. Preserve evidence references
    citations = [
        {
            "chunk_id": passage["chunk_id"],
            "document_id": passage["document_id"],
            "source_type": passage["source_type"],
            "page": passage.get("page")
        }
        for passage in passages
    ]

    # 5. Produce a concise, deterministic summary
    summary = {
        "claim_id": claim_id,
        "claim_status": claim["claim_status"],
        "damage_type": claim["damage_type"],
        "policy_number": claim["policy_number"],
        "policy_active_on_date": coverage_result[
            "policy_active_on_date"
        ],
        "coverage_result": coverage_result[
            "coverage_result"
        ],
        "missing_evidence": claim.get(
            "evidence_missing", []
        ),
        "citations": citations,
        "preliminary": True,
        "human_review_required": True
    }

    return {
        "ok": True,
        "summary": summary,
        "passages": passages,
        "tool_calls": tool_calls,
        "tool_logs": tool_logs
    }