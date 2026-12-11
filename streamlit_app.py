"""
KnowledgeHub V2 | Northstar Assurance
Premium Multi-Agent Claims Intelligence Cockpit

Backend:
    python -m uvicorn knowledgehub.api.main:app --reload

Frontend:
    python -m streamlit run streamlit_app.py
"""

import json
import os
from html import escape
from textwrap import dedent
from uuid import uuid4

import requests
import streamlit as st


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="KnowledgeHub V2 | Claims Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

API = os.getenv(
    "KNOWLEDGEHUB_API_URL",
    "http://127.0.0.1:8000"
).rstrip("/")

TIMEOUT = (4, 120)


# ============================================================
# 2. PREMIUM DESIGN
# ============================================================

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #0b1930;
    --teal: #0d9488;
    --ink: #13243c;
    --muted: #64748b;
    --border: #e5ecf4;
}

html, body, [data-testid="stApp"] {
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stApp"] {
    background:
        radial-gradient(
            ellipse at 85% 0%,
            #e5f6f3 0%,
            transparent 38%
        ),
        #f5f8fc;
    color: var(--ink);
}

.block-container {
    max-width: 1400px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #0b1930 !important;
    border-right: 1px solid #172b48;
}

[data-testid="stSidebar"] * {
    color: #e9f2fc;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    border-radius: 12px;
    padding: 9px 10px;
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif;
    letter-spacing: -.035em;
}

.kh-hero {
    position: relative;
    overflow: hidden;
    padding: 32px 36px;
    border-radius: 24px;
    background: linear-gradient(
        115deg,
        #0b1c36 0%,
        #103653 58%,
        #0b716f 100%
    );
    box-shadow: 0 15px 35px rgba(16,36,61,.14);
    margin-bottom: 26px;
}

.kh-hero::after {
    content: '✦';
    position: absolute;
    right: 36px;
    top: -65px;
    font-size: 230px;
    color: rgba(255,255,255,.06);
    pointer-events: none;
}

.kh-eyebrow {
    color: #79e7d9;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: .17em;
    margin-bottom: 12px;
}

.kh-hero-title {
    color: white;
    font-family: 'Manrope', sans-serif;
    font-size: clamp(26px, 3vw, 39px);
    font-weight: 800;
    letter-spacing: -.045em;
    line-height: 1.2;
    margin-bottom: 12px;
}

.kh-hero-subtitle {
    color: #c7d9e7;
    font-size: 15px;
    line-height: 1.7;
    max-width: 690px;
}

.kh-brand {
    padding: 18px 7px 25px;
}

.kh-brand-label {
    font-size: 11px;
    letter-spacing: .17em;
    font-weight: 800;
    color: #86e5d7;
}

.kh-brand-title {
    font-family: 'Manrope', sans-serif;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -.05em;
    color: white;
    margin-top: 9px;
}

.kh-brand-caption {
    color: #a5b9ce;
    font-size: 12px;
    margin-top: 7px;
}

.kh-card {
    background: white;
    border: 1px solid #e5ecf4;
    border-radius: 19px;
    padding: 24px;
    margin: 10px 0;
    box-shadow: 0 8px 25px rgba(21,48,82,.04);
    min-height: 190px;
}

.kh-card-kicker {
    color: #0c9187;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: .12em;
    margin-bottom: 14px;
}

.kh-card-title {
    color: #10233d;
    font-family: 'Manrope', sans-serif;
    font-size: 18px;
    font-weight: 800;
    margin-bottom: 10px;
}

.kh-card-text {
    color: #64748b;
    font-size: 13px;
    line-height: 1.7;
    margin-bottom: 17px;
}

.kh-pill {
    display: inline-block;
    padding: 6px 12px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 800;
    background: #e4f7f2;
    color: #08796e;
}

.kh-pill.amber {
    background: #fff1d9;
    color: #9b5a09;
}

.kh-pill.blue {
    background: #eaf2ff;
    color: #315f9f;
}

.kh-section-title {
    font-family: 'Manrope', sans-serif;
    font-size: 20px;
    font-weight: 800;
    color: #10233d;
    margin: 24px 0 14px;
}

.kh-sidebar-note {
    padding: 15px;
    border: 1px solid #274460;
    border-radius: 13px;
    background: #132a46;
    color: #d1e4ef;
    font-size: 12px;
    line-height: 1.7;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e5ecf4;
    border-radius: 18px;
    padding: 18px 20px;
    box-shadow: 0 8px 25px rgba(21,48,82,.035);
    min-width: 0;
}

[data-testid="stMetricValue"] {
    color: #10233d;
    font-size: clamp(20px, 2vw, 29px) !important;
    font-weight: 800;
    overflow-wrap: anywhere;
}

[data-testid="stButton"] button[kind="primary"],
[data-testid="stFormSubmitButton"] button[kind="primary"] {
    background: #0d9488;
    border: 0;
    border-radius: 11px;
    font-weight: 700;
    color: white;
}

[data-testid="stButton"] button,
[data-testid="stFormSubmitButton"] button {
    border-radius: 11px;
}

.kh-footer {
    color: #8090a5;
    text-align: center;
    font-size: 11px;
    letter-spacing: .07em;
    padding-top: 35px;
}

@media (max-width: 768px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .kh-hero {
        padding: 25px 22px;
    }

    .kh-card {
        min-height: auto;
    }
}
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)


# ============================================================
# 3. HTML HELPERS
# ============================================================

def render_html(html_text):
    st.markdown(
        dedent(html_text).strip(),
        unsafe_allow_html=True
    )


def page_header(eyebrow, title, subtitle):

    render_html(f"""
    <div class="kh-hero">
        <div class="kh-eyebrow">{escape(eyebrow)}</div>
        <div class="kh-hero-title">{escape(title)}</div>
        <div class="kh-hero-subtitle">{escape(subtitle)}</div>
    </div>
    """)


def section_title(title):

    render_html(
        f'<div class="kh-section-title">{escape(title)}</div>'
    )


def workflow_card(number, label, title, description, badge):

    render_html(f"""
    <div class="kh-card">
        <div class="kh-card-kicker">
            {escape(number)} / {escape(label)}
        </div>
        <div class="kh-card-title">{escape(title)}</div>
        <div class="kh-card-text">{escape(description)}</div>
        <span class="kh-pill">{escape(badge)}</span>
    </div>
    """)


def status_badge(status):

    status = str(status or "unknown")

    if status in (
        "needs_information",
        "needs_review",
        "pending_review"
    ):
        color = "amber"

    elif status in ("error", "failed"):
        color = "blue"

    else:
        color = ""

    label = status.replace("_", " ").title()

    render_html(
        f'<span class="kh-pill {color}">{escape(label)}</span>'
    )


def show_list(title, items):

    st.markdown(f"**{title}**")

    if not items:
        st.caption("No items reported.")
        return

    for item in items:
        st.write(f"• {item}")


# ============================================================
# 4. SESSION STATE
# ============================================================

STATE_DEFAULTS = {
    "assessment_result_data": None,
    "multiagent_result_data": None,
    "graph_result_data": None,
    "audit_result_data": None,
    "stream_events_data": [],
    "last_review_data": None,
    "active_review_id": "",
    "active_idempotency_key": "",
    "chat_messages_data": [],
}

for key, value in STATE_DEFAULTS.items():

    if key not in st.session_state:
        st.session_state[key] = value

if "chat_session_id" not in st.session_state:
    st.session_state["chat_session_id"] = f"ui-{uuid4().hex}"


# ============================================================
# 5. API HELPERS
# ============================================================

def request_api(method, path, payload=None, headers=None):

    try:

        response = requests.request(
            method,
            f"{API}{path}",
            json=payload,
            headers=headers,
            timeout=TIMEOUT
        )

        try:
            body = response.json()
        except ValueError:
            body = {"detail": response.text[:500]}

        if not response.ok:

            detail = (
                body.get("detail", body)
                if isinstance(body, dict)
                else body
            )

            return None, f"HTTP {response.status_code}: {detail}"

        return body, None

    except requests.exceptions.RequestException as error:

        return (
            None,
            f"API unavailable: {type(error).__name__}. "
            f"Confirm FastAPI is running at {API}."
        )


def show_error(error):

    if error:
        st.error(error)


def show_citations(items):

    if not items:
        st.info("No citations returned.")
        return

    for index, item in enumerate(items, 1):

        document_id = item.get("document_id", "Unknown")
        chunk_id = item.get("chunk_id", "")

        with st.expander(
            f"{index:02d} · {document_id} · {chunk_id}"
        ):

            st.caption(
                f"Page: {item.get('page', 'N/A')} | "
                f"Source: {item.get('source_type', 'N/A')}"
            )

            if item.get("content"):
                st.write(item["content"])


# ============================================================
# 6. SIDEBAR
# ============================================================

with st.sidebar:

    render_html("""
    <div class="kh-brand">
        <div class="kh-brand-label">
            NORTHSTAR ASSURANCE
        </div>
        <div class="kh-brand-title">
            ✦ KnowledgeHub V2
        </div>
        <div class="kh-brand-caption">
            Multi-Agent Claims Intelligence
        </div>
    </div>
    """)

    page = st.radio(
        "Workspace",
        [
            "Overview",
            "Claim assessment",
            "Multi-Agent Assessment",
            "Knowledge assistant",
            "Knowledge graph",
            "Review desk",
            "Audit trail",
            "Live progress"
        ],
        label_visibility="collapsed",
        key="navigation_widget"
    )

    st.divider()

    st.caption("CONNECTED SERVICE")

    st.code(API, language=None)

    if st.button(
        "↻ Check connection",
        use_container_width=True
    ):

        health, error = request_api("GET", "/health")

        if error:
            st.error("API Offline")
        else:
            st.success("API Online")

    render_html("""
    <div class="kh-sidebar-note">
        <strong>SYNTHETIC DATA ONLY</strong>
        <br><br>
        All coverage outcomes and estimates are preliminary.
        <br><br>
        Human review is required.
        No claim settlement actions are available.
    </div>
    """)


# ============================================================
# 7. OVERVIEW
# ============================================================

if page == "Overview":

    page_header(
        "INTELLIGENT CLAIMS OPERATIONS",
        "Clarity for every claim.",
        "An evidence-grounded, multi-agent workspace for "
        "preliminary assessments, policy intelligence "
        "and human review."
    )

    health, error = request_api("GET", "/health")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "API Status",
        "Online" if not error else "Offline"
    )

    col2.metric("Assessment", "Human Review")
    col3.metric("Intelligence", "Multi-Agent")
    col4.metric("Data", "Synthetic")

    section_title("Your workflow")

    col1, col2, col3 = st.columns(3)

    with col1:
        workflow_card(
            "01",
            "UNDERSTAND",
            "Find authoritative evidence",
            "Ask grounded questions and inspect exact "
            "source chunks before acting.",
            "Cited RAG"
        )

    with col2:
        workflow_card(
            "02",
            "ASSESS",
            "Run specialist analysis",
            "A supervisor coordinates claims, policy, "
            "evidence and repair specialists.",
            "Multi-Agent"
        )

    with col3:
        workflow_card(
            "03",
            "REVIEW",
            "Keep humans in control",
            "Submit review requests, record decisions "
            "and inspect the audit timeline.",
            "Human Review"
        )

    section_title("Quick start")

    st.info(
        "Select **Multi-Agent Assessment** and enter "
        "**CLM-1004** to see the specialist workflow."
    )


# ============================================================
# 8. CLAIM ASSESSMENT
# ============================================================

elif page == "Claim assessment":

    page_header(
        "CLAIMS WORKBENCH",
        "Preliminary assessment",
        "Retrieve authoritative claim facts, deterministic "
        "coverage results, cited evidence and execution traces."
    )

    with st.form("claim_assessment_form"):

        col1, col2 = st.columns([3, 1])

        claim_id = col1.text_input(
            "Claim ID",
            value="CLM-1004",
            key="assessment_claim_widget"
        ).strip()

        run = col2.form_submit_button(
            "Run assessment",
            type="primary",
            use_container_width=True
        )

    if run:

        if not claim_id:
            st.warning("Enter a claim ID.")

        else:

            with st.spinner("Running controlled assessment..."):

                data, error = request_api(
                    "POST",
                    f"/claims/{claim_id}/preliminary-assessment"
                )

            if error:
                show_error(error)
            else:
                st.session_state["assessment_result_data"] = data

    data = st.session_state.get("assessment_result_data")

    if data:

        estimate = data.get("estimate") or {}

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Claim", data.get("claim_id", "N/A"))

        col2.metric(
            "Policy",
            str(data.get("policy_status") or "unknown").title()
        )

        col3.metric(
            "Coverage",
            str(
                data.get("coverage_result") or "unknown"
            ).replace("_", " ").title()
        )

        total = estimate.get("total")

        col4.metric(
            "Estimate",
            f"₹{total:,.0f}" if total is not None else "N/A"
        )

        section_title("Assessment outcome")

        status_badge(data.get("status"))

        st.write(
            data.get(
                "recommendation",
                "Human review required."
            )
        )

        missing = data.get("missing_information") or []

        if missing:
            st.warning(
                "Missing information: "
                + ", ".join(map(str, missing))
            )

        tab1, tab2, tab3 = st.tabs(
            ["Report", "Evidence", "Execution trace"]
        )

        with tab1:

            report = data.get("preliminary_report") or {}

            st.subheader("Assessment summary")

            st.write(
                report.get(
                    "summary",
                    "No summary available."
                )
            )

            st.info(
                report.get(
                    "uncertainty",
                    "Human review required before progression."
                )
            )

            if estimate:

                st.subheader("Indicative cost breakdown")

                st.dataframe(
                    estimate.get("line_items", []),
                    use_container_width=True,
                    hide_index=True
                )

        with tab2:
            show_citations(data.get("citations", []))

        with tab3:

            trace = data.get("execution_trace", [])

            if trace:
                st.dataframe(
                    trace,
                    use_container_width=True,
                    hide_index=True
                )

            st.caption(
                f"Execution thread: "
                f"{data.get('thread_id', 'N/A')}"
            )


# ============================================================
# 9. MULTI-AGENT ASSESSMENT
# ============================================================

elif page == "Multi-Agent Assessment":

    page_header(
        "SUPERVISED MULTI-AGENT INTELLIGENCE",
        "Multi-Agent Assessment",
        "A deterministic supervisor coordinates specialized "
        "workers for claim facts, policy interpretation, "
        "evidence requirements and repair estimation."
    )

    with st.form("multiagent_assessment_form"):

        col1, col2 = st.columns([3, 1])

        claim_id = col1.text_input(
            "Claim ID",
            value="CLM-1004",
            key="multiagent_claim_widget"
        ).strip()

        run = col2.form_submit_button(
            "Run Multi-Agent Assessment",
            type="primary",
            use_container_width=True
        )

    if run:

        if not claim_id:
            st.warning("Enter a claim ID.")

        else:

            with st.spinner(
                "Supervisor coordinating specialist agents..."
            ):

                data, error = request_api(
                    "POST",
                    f"/claims/{claim_id}/multiagent-assessment"
                )

            if error:
                show_error(error)

            else:
                st.session_state["multiagent_result_data"] = data

    data = st.session_state.get("multiagent_result_data")

    if data:

        assessment = data.get("coordinated_assessment") or {}
        policy = data.get("policy_result") or {}

        policy_agent = data.get("policy_finding") or {}
        evidence_agent = data.get("evidence_finding") or {}
        repair_agent = data.get("repair_finding") or {}

        policy_finding = policy_agent.get("finding") or {}
        evidence_finding = evidence_agent.get("finding") or {}
        repair_finding = repair_agent.get("finding") or {}

        # ----------------------------------------------------
        # SUMMARY CARDS
        # ----------------------------------------------------

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Claim",
            data.get("claim_id", "N/A")
        )

        col2.metric(
            "Coverage",
            str(
                policy.get("coverage_result") or "unknown"
            ).replace("_", " ").title()
        )

        total = repair_finding.get("total")

        col3.metric(
            "Estimate",
            f"₹{total:,.0f}" if total is not None else "N/A"
        )

        col4.metric(
            "Specialists",
            "4"
        )

        section_title("Coordinated Preliminary Assessment")

        status_badge(data.get("status"))

        st.info(
            "All findings are preliminary. "
            "Human review is required before claim progression."
        )

        missing = assessment.get("missing_information") or []

        if missing:

            st.warning(
                "Missing information: "
                + ", ".join(map(str, missing))
            )

        uncertainty = assessment.get("uncertainty") or []

        if uncertainty:

            with st.expander("Assessment uncertainty"):

                show_list(
                    "Uncertainty reported by specialists",
                    uncertainty
                )

        # ----------------------------------------------------
        # SPECIALIST TABS
        # ----------------------------------------------------

        tab1, tab2, tab3, tab4, tab5 = st.tabs(
            [
                "Claims Analyst",
                "Policy Specialist",
                "Evidence Specialist",
                "Repair Specialist",
                "Supervisor Trace"
            ]
        )

        # ----------------------------------------------------
        # CLAIMS ANALYST
        # ----------------------------------------------------

        with tab1:

            st.subheader("Authoritative Claim Facts")

            st.caption(
                "Facts originate from the synthetic claims "
                "database, not Gemini-generated values."
            )

            col1, col2 = st.columns(2)

            # FIX: Use st.markdown() within each column.
            # Do not use col1.write() with multiple arguments.

            with col1:

                st.markdown(
                    f"**Claim ID:** "
                    f"{data.get('claim_id', 'N/A')}"
                )

                st.markdown(
                    f"**Claim Status:** "
                    f"{assessment.get('claim_status', 'N/A')}"
                )

            with col2:

                st.markdown(
                    f"**Policy Number:** "
                    f"{policy.get('policy_number', 'N/A')}"
                )

                st.markdown(
                    f"**Coverage Result:** "
                    f"{policy.get('coverage_result', 'N/A')}"
                )

            st.subheader("Recorded Evidence")

            show_list(
                "Evidence present",
                evidence_finding.get("present_evidence", [])
            )

            show_list(
                "Evidence missing",
                evidence_finding.get("missing_evidence", [])
            )

            with st.expander("Complete coordinated assessment"):
                st.json(assessment)

        # ----------------------------------------------------
        # POLICY SPECIALIST
        # ----------------------------------------------------

        with tab2:

            st.subheader("Gemini Policy Interpretation")

            st.caption(
                "This specialist interprets retrieved policy "
                "passages but cannot override deterministic coverage."
            )

            show_list(
                "Applicable clauses",
                policy_finding.get("applicable_clauses", [])
            )

            show_list(
                "Exclusions",
                policy_finding.get("exclusions", [])
            )

            show_list(
                "Potential conflicts",
                policy_finding.get("conflicts", [])
            )

            show_list(
                "Uncertainty",
                policy_finding.get("uncertainty", [])
            )

            section_title("Policy Citations")

            show_citations(
                policy_agent.get("citations", [])
            )

        # ----------------------------------------------------
        # EVIDENCE SPECIALIST
        # ----------------------------------------------------

        with tab3:

            st.subheader("Evidence Requirements Analysis")

            st.caption(
                "Gemini interprets SOP requirements. "
                "Recorded evidence facts remain authoritative."
            )

            show_list(
                "Required evidence",
                evidence_finding.get("required_evidence", [])
            )

            st.markdown("**Evidence present**")

            present = evidence_finding.get(
                "present_evidence",
                []
            )

            if present:
                for item in present:
                    st.success(item)
            else:
                st.caption("No evidence items reported.")

            st.markdown("**Evidence missing**")

            missing_items = evidence_finding.get(
                "missing_evidence",
                []
            )

            if missing_items:
                for item in missing_items:
                    st.warning(item)
            else:
                st.success("No missing evidence recorded.")

            st.subheader("Next Process Step")

            st.info(
                evidence_finding.get(
                    "next_process_step",
                    "Human review required."
                )
            )

            show_list(
                "Uncertainty",
                evidence_finding.get("uncertainty", [])
            )

            section_title("SOP Citations")

            show_citations(
                evidence_agent.get("citations", [])
            )

        # ----------------------------------------------------
        # REPAIR SPECIALIST
        # ----------------------------------------------------

        with tab4:

            st.subheader("Deterministic Repair Estimate")

            st.caption(
                "Amounts come from the synthetic rate card. "
                "Gemini does not calculate or modify these totals."
            )

            total = repair_finding.get("total")

            st.metric(
                "Indicative Total",
                f"₹{total:,.0f}" if total is not None else "N/A"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Parts",
                f"₹{repair_finding.get('parts', 0):,.0f}"
            )

            col2.metric(
                "Labour",
                f"₹{repair_finding.get('labour', 0):,.0f}"
            )

            col3.metric(
                "Tax",
                f"₹{repair_finding.get('tax', 0):,.0f}"
            )

            st.write(
                repair_finding.get("explanation", "")
            )

            st.dataframe(
                repair_finding.get("line_items", []),
                use_container_width=True,
                hide_index=True
            )

            show_list(
                "Assumptions",
                repair_finding.get("assumptions", [])
            )

        # ----------------------------------------------------
        # SUPERVISOR TRACE
        # ----------------------------------------------------

        with tab5:

            st.subheader("Multi-Agent Execution Trace")

            trace = data.get("execution_trace", [])

            if trace:

                st.dataframe(
                    trace,
                    use_container_width=True,
                    hide_index=True
                )

                st.metric(
                    "Recorded node executions",
                    len(trace)
                )

            else:
                st.info("No execution trace available.")

            st.caption(
                "The supervisor routes execution using "
                "structured LangGraph state."
            )

        section_title("Human Review Requirement")

        st.warning(
            "This assessment does not automatically create "
            "a review request. Use the Review Desk to initiate "
            "the existing human-review workflow."
        )


# ============================================================
# 10. KNOWLEDGE ASSISTANT
# ============================================================

elif page == "Knowledge assistant":

    page_header(
        "GROUNDED KNOWLEDGE",
        "Ask with confidence.",
        "Answers from indexed policies and SOPs, "
        "with citations and explicit abstention."
    )

    with st.expander("Retrieval settings"):

        col1, col2, col3 = st.columns(3)

        mode = col1.selectbox(
            "Retrieval mode",
            ["dense", "hybrid"],
            key="retrieval_mode_widget"
        )

        sources = col2.multiselect(
            "Sources",
            ["policy", "sop", "historical_claim"],
            default=["policy", "sop"],
            key="retrieval_sources_widget"
        )

        top_k = col3.slider(
            "Top passages",
            1,
            8,
            5,
            key="retrieval_topk_widget"
        )

    for entry in st.session_state["chat_messages_data"]:

        with st.chat_message(entry["role"]):

            st.write(entry["text"])

            if entry.get("citations"):

                with st.expander("View citations"):
                    show_citations(entry["citations"])

    question = st.chat_input(
        "Ask about motor claims, policy wording, or evidence...",
        key="knowledge_chat_widget"
    )

    if question:

        st.session_state["chat_messages_data"].append({
            "role": "user",
            "text": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Retrieving grounded evidence..."):

                payload = {
                    "question": question,
                    "source_types": sources or None,
                    "top_k": top_k,
                    "session_id": st.session_state["chat_session_id"],
                    "retrieval_mode": mode,
                    "role": "claims_officer",
                    "effective_date": None
                }

                data, error = request_api(
                    "POST",
                    "/knowledge/query",
                    payload
                )

            if error:
                st.error(error)

            else:

                answer = data.get(
                    "answer",
                    "No answer returned."
                )

                st.write(answer)

                if data.get("abstained"):

                    st.caption(
                        "KnowledgeHub abstained because "
                        "evidence was insufficient."
                    )

                if data.get("citations"):

                    with st.expander("View citations"):
                        show_citations(data["citations"])

                st.session_state["chat_messages_data"].append({
                    "role": "assistant",
                    "text": answer,
                    "citations": data.get("citations", [])
                })


# ============================================================
# 11. KNOWLEDGE GRAPH
# ============================================================

elif page == "Knowledge graph":

    page_header(
        "RELATIONSHIP INTELLIGENCE",
        "Explore connected evidence.",
        "Inspect direct and two-hop knowledge relationships "
        "with document provenance."
    )

    with st.form("knowledge_graph_form"):

        entity = st.text_input(
            "Entity",
            value="surveyor assignment",
            key="graph_entity_widget"
        )

        explore = st.form_submit_button(
            "Explore relationships",
            type="primary"
        )

    if explore:

        with st.spinner("Exploring knowledge relationships..."):

            data, error = request_api(
                "POST",
                "/knowledge/graph",
                {"entity": entity}
            )

        if error:
            show_error(error)

        else:
            st.session_state["graph_result_data"] = data

    graph_data = st.session_state.get("graph_result_data")

    if graph_data:

        if isinstance(graph_data, dict):

            status_badge(
                "abstained"
                if graph_data.get("abstained")
                else "evidence_found"
            )

            section_title("Relationship findings")

            st.write(
                graph_data.get("answer", graph_data)
            )

            with st.expander("Structured response"):
                st.json(graph_data)

        else:
            st.write(graph_data)


# ============================================================
# 12. REVIEW DESK
# ============================================================

elif page == "Review desk":

    page_header(
        "HUMAN OVERSIGHT",
        "Review decisions",
        "Create a traceable review request or record "
        "a human decision. Progression is not claim settlement."
    )

    tab1, tab2 = st.tabs(
        ["Submit for review", "Record decision"]
    )

    with tab1:

        with st.form("submit_review_form"):

            claim_id = st.text_input(
                "Claim ID",
                value="CLM-1004",
                key="review_claim_widget"
            )

            idempotency_key = st.text_input(
                "Idempotency key",
                value="",
                key="review_idempotency_widget",
                help="Reuse the same key to prevent duplicate reviews."
            )

            submit = st.form_submit_button(
                "Create review request",
                type="primary",
                use_container_width=True
            )

        if submit:

            if not claim_id.strip():
                st.error("Claim ID is required.")

            else:

                key = (
                    idempotency_key.strip()
                    or f"ui-{uuid4().hex}"
                )

                with st.spinner("Submitting for human review..."):

                    data, error = request_api(
                        "POST",
                        f"/claims/{claim_id.strip()}/submit-for-review",
                        headers={"Idempotency-Key": key}
                    )

                if error:
                    show_error(error)

                else:

                    st.success(
                        "Review request created or reused."
                    )

                    st.session_state["last_review_data"] = data
                    st.session_state["active_review_id"] = (
                        data.get("review_id", "")
                    )
                    st.session_state["active_idempotency_key"] = key

        review_data = st.session_state.get("last_review_data")

        if review_data:

            st.metric(
                "Review ID",
                review_data.get("review_id", "N/A")
            )

            status_badge(
                review_data.get("current_status")
            )

            st.write(
                "Original recommendation:",
                review_data.get(
                    "original_recommendation",
                    "N/A"
                )
            )

            st.caption(
                "Idempotency key: "
                + st.session_state.get(
                    "active_idempotency_key",
                    ""
                )
            )

    with tab2:

        st.warning(
            "Demo mode: reviewer identity is not authenticated. "
            "Use only synthetic test records."
        )

        confirmed = st.checkbox(
            "I understand this records a persistent "
            "human-review decision for synthetic data.",
            key="review_confirmation_widget"
        )

        with st.form("review_decision_form"):

            review_id = st.text_input(
                "Review ID",
                value=st.session_state.get(
                    "active_review_id",
                    ""
                ),
                key="decision_review_id_widget"
            )

            reviewer_id = st.text_input(
                "Reviewer ID",
                value="REVIEWER-001",
                key="decision_reviewer_widget"
            )

            decision = st.selectbox(
                "Decision",
                [
                    "request_more_information",
                    "override",
                    "approve"
                ],
                key="review_decision_widget"
            )

            reason = st.text_area(
                "Reason",
                key="review_reason_widget"
            )

            recommendation = st.selectbox(
                "New recommendation (override only)",
                [
                    "needs_review",
                    "needs_information",
                    "ready_for_human_review"
                ],
                key="review_recommendation_widget"
            )

            send = st.form_submit_button(
                "Record decision",
                type="primary",
                disabled=not confirmed,
                use_container_width=True
            )

        if send:

            if not review_id.strip():
                st.error("Review ID is required.")

            elif not reviewer_id.strip():
                st.error("Reviewer ID is required.")

            elif (
                decision in (
                    "override",
                    "request_more_information"
                )
                and not reason.strip()
            ):
                st.error(
                    "A reason is required for this decision."
                )

            else:

                payload = {
                    "decision": decision,
                    "reviewer_id": reviewer_id.strip(),
                    "reason": reason.strip(),
                    "new_recommendation": (
                        recommendation
                        if decision == "override"
                        else None
                    )
                }

                with st.spinner(
                    "Recording human-review decision..."
                ):

                    data, error = request_api(
                        "POST",
                        f"/reviews/{review_id.strip()}/decision",
                        payload
                    )

                if error:
                    show_error(error)

                else:

                    st.success(
                        "Human decision recorded successfully."
                    )

                    st.json(
                        data.get("decision", data)
                    )

                    st.info(
                        "Check the Audit Trail for the recorded decision."
                    )


# ============================================================
# 13. AUDIT TRAIL
# ============================================================

elif page == "Audit trail":

    page_header(
        "TRACEABILITY",
        "Case audit timeline",
        "Follow review requests and human decisions "
        "with timestamps, reasons and status transitions."
    )

    with st.form("case_audit_form"):

        case_id = st.text_input(
            "Case ID",
            value="CLM-1004",
            key="audit_case_widget"
        )

        fetch = st.form_submit_button(
            "Load audit history",
            type="primary",
            use_container_width=True
        )

    if fetch:

        if not case_id.strip():
            st.warning("Enter a case ID.")

        else:

            with st.spinner("Loading audit history..."):

                data, error = request_api(
                    "GET",
                    f"/cases/{case_id.strip()}/audit"
                )

            if error:
                show_error(error)

            else:
                st.session_state["audit_result_data"] = data

    audit_data = st.session_state.get("audit_result_data")

    if audit_data:

        st.metric(
            "Recorded events",
            audit_data.get("total_events", 0)
        )

        timeline = audit_data.get("timeline", [])

        if not timeline:
            st.info("No audit events found for this case.")

        for event in timeline:

            event_name = str(
                event.get("event", "event")
            ).replace("_", " ").title()

            with st.expander(
                f"{event_name} · {event.get('timestamp', '')}"
            ):
                st.json(event)

        st.download_button(
            "Download audit JSON",
            data=json.dumps(audit_data, indent=2),
            file_name=(
                f"audit_{audit_data.get('case_id', 'case')}.json"
            ),
            mime="application/json",
            key="audit_download_button"
        )


# ============================================================
# 14. LIVE PROGRESS
# ============================================================

elif page == "Live progress":

    page_header(
        "LIVE EXECUTION",
        "Assessment event stream",
        "Watch safe, timestamped progress events "
        "as the preliminary assessment graph runs."
    )

    claim_id = st.text_input(
        "Claim ID",
        value="CLM-1004",
        key="stream_claim_widget"
    )

    start = st.button(
        "Start live assessment",
        type="primary",
        key="stream_start_button"
    )

    if start:

        if not claim_id.strip():
            st.warning("Enter a claim ID.")

        else:

            progress = st.empty()
            events = []
            event_area = st.container()

            try:

                with requests.get(
                    f"{API}/claims/{claim_id.strip()}/assessment-stream",
                    stream=True,
                    timeout=(4, 120)
                ) as response:

                    response.raise_for_status()

                    for line in response.iter_lines(
                        decode_unicode=True
                    ):

                        if not line:
                            continue

                        if not line.startswith("data: "):
                            continue

                        try:
                            event = json.loads(line[6:])
                        except ValueError:
                            continue

                        events.append(event)

                        with event_area:

                            event_name = event.get(
                                "event",
                                "unknown"
                            )

                            message = event.get(
                                "message",
                                ""
                            )

                            if event_name == "failed":
                                st.error(f"✕ {message}")

                            elif event_name == "completed":
                                st.success(f"✓ {message}")

                            else:
                                st.info(
                                    f"{event_name.replace('_', ' ').title()} "
                                    f"· {message}"
                                )

                        progress.caption(
                            f"Execution: "
                            f"{event.get('execution_id', '')} "
                            f"· {len(events)} events"
                        )

                st.session_state["stream_events_data"] = events

            except requests.exceptions.RequestException as error:

                st.error(
                    f"Stream unavailable: {type(error).__name__}. "
                    "Confirm the API server is running."
                )

    stream_events = st.session_state.get("stream_events_data")

    if stream_events:

        with st.expander("Full event log"):

            st.dataframe(
                stream_events,
                use_container_width=True,
                hide_index=True
            )


# ============================================================
# 15. FOOTER
# ============================================================

render_html("""
<div class="kh-footer">
    KNOWLEDGEHUB V2 · NORTHSTAR ASSURANCE ·
    SYNTHETIC DATA PILOT · HUMAN REVIEW REQUIRED
</div>
""")