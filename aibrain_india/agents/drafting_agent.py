"""
drafting_agent — document-type router to Wolfgang_rush drafting plugins (v0.2).

v0.1: stub returning a placeholder.
v0.2: detects the Indian legal document type from a free-text drafting
      request and routes to the matching Wolfgang_rush drafting skill
      / plugin family. Drafting itself is performed by the separate
      drafting pipeline; this agent only classifies + points.

PROVENANCE: keyword classification (assistive, not authoritative).
"""

import re


# Classification rules — first match wins.
# (pattern, doc_type, suggested_skill)
# Order is intentional: most-specific before generic ("bail" before any
# bare "petition"; "anticipatory" before plain "bail"; etc.).
_RULES = [
    (
        re.compile(r"\banticipatory\s+bail\b", re.I),
        "Anticipatory Bail Application",
        "indian-hc-drafting:anticipatory-bail-draft",
    ),
    (
        re.compile(r"\bregular\s+bail\b", re.I),
        "Regular Bail Application",
        "indian-hc-drafting:bail-draft",
    ),
    (
        re.compile(r"\bquashing\b|\b482\b|\b528\s+bnss\b", re.I),
        "Quashing Petition (s.482 CrPC / s.528 BNSS)",
        "indian-hc-drafting:application-482-draft",
    ),
    (
        re.compile(r"\bwrit\b|\b226\b|\b227\b", re.I),
        "Civil Writ Petition",
        "indian-hc-drafting:civil-wp-draft",
    ),
    (
        re.compile(r"\bcriminal\s+appeal\b", re.I),
        "Criminal Appeal",
        "indian-hc-drafting:criminal-appeal-draft",
    ),
    (
        re.compile(r"\bcriminal\s+revision\b", re.I),
        "Criminal Revision",
        "indian-hc-drafting:criminal-revision-draft",
    ),
    (
        re.compile(r"\bsecond\s+appeal\b", re.I),
        "Second Appeal (s.100 CPC)",
        "indian-hc-drafting:second-appeal-draft",
    ),
    (
        re.compile(r"\bfirst\s+appeal\b", re.I),
        "First Appeal",
        "indian-hc-drafting:first-appeal-draft",
    ),
    (re.compile(r"\bpil\b", re.I), "Public Interest Litigation", "indian-hc-drafting:pil-draft"),
    (
        re.compile(r"\bslp\b", re.I),
        "Special Leave Petition",
        "supreme-court-drafting:slp-civil-draft",
    ),
    (
        re.compile(r"\beviction\b|\brent\b", re.I),
        "Rent Control matter",
        "indian-rent-control-drafting",
    ),
    (
        re.compile(r"\bincome\s+tax\b|\bcit\(a\)\b|\bitat\b|\bform\s*35\b|\bform\s*36\b", re.I),
        "Direct Tax appeal",
        "indian-tax-drafting",
    ),
    (
        re.compile(
            r"\breply\b|\brejoinder\b|\bwritten\s+statement\b|\baffidavit\b|\bplaint\b|\bpetition\b|\bdraft\b",
            re.I,
        ),
        "General pleading",
        "personaldraftingstack",
    ),
]


def _classify(payload: str):
    """Return (doc_type, suggested_skill) — first matching rule wins, else default."""
    text = payload or ""
    for pat, doc_type, skill in _RULES:
        if pat.search(text):
            return doc_type, skill
    return "Unclassified drafting request", "personaldraftingstack"


def handle(payload: str) -> dict:
    """Detect the document type from payload and route to the matching
    Wolfgang_rush drafting skill / plugin family.

    Does NOT generate a draft — the drafting pipeline handles that.
    """
    doc_type, skill = _classify(payload)
    return {
        "agent": "drafting_agent",
        "status": "v0.2 - document-type router",
        "doc_type": doc_type,
        "suggested_skill": skill,
        "next_step": "Invoke the skill via the drafting pipeline; supply the case folder.",
        "note": "Detection is keyword-based and assistive. Confirm the document type before drafting.",
    }
