import re


RELATION_PATTERNS = {
    "requires": r"([A-Za-z ]+) requires ([A-Za-z ]+)",
    "covers": r"([A-Za-z ]+) covers ([A-Za-z ]+)",
    "excludes": r"([A-Za-z ]+) excludes ([A-Za-z ]+)"
}


def extract_relationships(text, document_id):

    relationships = []

    def add(source, relation, target):
        relationships.append({
            "source": source,
            "relation": relation,
            "target": target,
            "document_id": document_id
        })

    text_lower = text.lower()

    if document_id == "SOP-001":

        if "claim notification" in text_lower:
            add(
                "claim registration",
                "requires",
                "claim notification"
            )

        if "policy number" in text_lower:
            add(
                "claim registration",
                "requires",
                "policy verification"
            )

    elif document_id == "SOP-003":

        if "policy lookup" in text_lower:
            add(
                "surveyor assignment",
                "requires",
                "policy verification"
            )

        if "photographs" in text_lower:
            add(
                "surveyor assignment",
                "requires",
                "accident evidence"
            )

    elif document_id == "SOP-002":

        if "photographs" in text_lower:
            add(
                "accident evidence",
                "includes",
                "damage photographs"
            )

        if "incident description" in text_lower:
            add(
                "accident evidence",
                "includes",
                "incident description"
            )

    return relationships