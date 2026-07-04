"""
compliance_agent — BCI Rule 36 firewall + DPDP compliance check (v0.1 skeleton).

v0.1: detects the Rule 36 / DPDP keyword class + returns a structured warning.
v0.2: adds self-laudatory superlative firewall (LinkedIn/website Rule 36 form).
v0.2+: full compliance check pipeline.

PROVENANCE: TRAINED for keyword set; STUB for compliance logic itself.
"""

from ailawfirm_india.core.ontology import BarCouncilRule

SUPERLATIVES = [
    "best",
    "top",
    "leading",
    "#1",
    "no. 1",
    "number one",
    "finest",
    "premier",
    "renowned",
    "award-winning",
]

PRACTICE_TERMS = [
    "advocate",
    "lawyer",
    "attorney",
    "law firm",
    "firm",
    "legal service",
    "legal services",
    "counsel",
    "chamber",
]


def handle(payload: str) -> dict:
    p = payload.lower()
    flags = []
    if any(k in p for k in ["solicit", "advertis", "promot"]):
        flags.append(
            {
                "rule": BarCouncilRule.RULE_36.value,
                "concern": "potential Rule 36 violation (solicitation / advertising)",
            }
        )
    has_superlative = any(s in p for s in SUPERLATIVES)
    has_practice_term = any(t in p for t in PRACTICE_TERMS)
    if has_superlative and has_practice_term:
        superlative_flag = {
            "rule": BarCouncilRule.RULE_36.value,
            "concern": "self-laudatory superlative about an advocate/firm — Rule 36 advertising risk",
        }
        if superlative_flag not in flags:
            flags.append(superlative_flag)
    if "dpdp" in p or "personal data" in p or "data fiduciary" in p:
        flags.append(
            {
                "rule": "DPDP Act 2023",
                "concern": "DPDP compliance check needed (v0.2+ real logic)",
            }
        )
    return {
        "agent": "compliance_agent",
        "status": "v0.2 — Rule 36 solicitation + superlative firewall + DPDP flag",
        "flags": flags,
        "note": "full compliance pipeline lands in v0.2+",
    }
