"""
deadline_agent — Indian limitation / deadline period engine (v0.2).

v0.1: stub returning the payload as-is.
v0.2: detects an optional start-date in the payload, classifies the
      limitation category by keyword, applies the Limitation Act 1963
      common-article period, and computes the deadline + days remaining.

PROVENANCE: TRAINED for the Limitation Act 1963 schedule (see
KNOWLEDGE_PROVENANCE.md).
"""

import re
from datetime import date, timedelta


_MONTHS = {
    "jan": 1,
    "january": 1,
    "feb": 2,
    "february": 2,
    "mar": 3,
    "march": 3,
    "apr": 4,
    "april": 4,
    "may": 5,
    "jun": 6,
    "june": 6,
    "jul": 7,
    "july": 7,
    "aug": 8,
    "august": 8,
    "sep": 9,
    "sept": 9,
    "september": 9,
    "oct": 10,
    "october": 10,
    "nov": 11,
    "november": 11,
    "dec": 12,
    "december": 12,
}

_DATE_PATTERNS = [
    re.compile(r"\b(\d{1,2})[-/](\d{1,2})[-/](\d{4})\b"),  # DD-MM-YYYY / DD/MM/YYYY
    re.compile(r"\b(\d{4})-(\d{1,2})-(\d{1,2})\b"),  # YYYY-MM-DD
    re.compile(r"\b(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})\b"),  # 12 Jan 2026
    re.compile(r"\b([A-Za-z]+)\s+(\d{1,2})\s+(\d{4})\b"),  # Jan 12 2026
]


def _safe_date(y: int, mo: int, d: int):
    """Return datetime.date(y, mo, d) or None if out of range."""
    try:
        return date(y, mo, d)
    except ValueError:
        return None


def _detect_date(text: str):
    """Return a datetime.date if a recognisable date appears in text, else None."""
    if not text:
        return None
    m = _DATE_PATTERNS[0].search(text)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        parsed = _safe_date(y, b, a) or _safe_date(y, a, b)
        if parsed is not None:
            return parsed
    m = _DATE_PATTERNS[1].search(text)
    if m:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        parsed = _safe_date(y, mo, d)
        if parsed is not None:
            return parsed
    m = _DATE_PATTERNS[2].search(text)
    if m:
        d = int(m.group(1))
        mo = _MONTHS.get(m.group(2).lower())
        if mo is not None:
            parsed = _safe_date(int(m.group(3)), mo, d)
            if parsed is not None:
                return parsed
    m = _DATE_PATTERNS[3].search(text)
    if m:
        mo = _MONTHS.get(m.group(1).lower())
        if mo is not None:
            parsed = _safe_date(int(m.group(3)), mo, int(m.group(2)))
            if parsed is not None:
                return parsed
    return None


def _classify(text: str):
    """First-match keyword classifier. Returns (category_label, period_days, article)."""
    low = text.lower()
    if (
        "letters patent" in low
        or "intra-court" in low
        or "intra court" in low
        or "same high court" in low
        or re.search(r"\blpa\b", low)
    ):
        return (
            "Intra-Court / Letters Patent Appeal (High Court)",
            30,
            "Art 117 Limitation Act 1963",
        )
    if "appeal" in low and ("high court" in low or " hc" in low):
        return ("Appeal to High Court", 90, "Art 116(a) Limitation Act 1963")
    if "appeal" in low and ("district" in low or "lower" in low or "subordinate" in low):
        return ("Appeal to District/Lower Court", 30, "Art 116 Limitation Act 1963")
    if "review" in low:
        return ("Review", 30, "Art 124 Limitation Act 1963")
    if "revision" in low:
        return ("Revision", 90, "Art 131 Limitation Act 1963")
    if "execution" in low:
        return ("Execution", 4380, "Art 136 Limitation Act 1963 (12 years)")
    if "written statement" in low or " ws " in low:
        return ("Written Statement", 30, "Order VIII R1 CPC (extendable to 90)")
    if "cheque" in low or "138" in low or "ni act" in low:
        return (
            "Cheque / NI Act s.138",
            30,
            "Sec 142 NI Act 1881 (complaint window; NOT the Limitation Act)",
        )
    if "possession" in low or "immovable" in low:
        return ("Possession / Immovable Property", 4380, "Art 65 Limitation Act 1963 (12 years)")
    if "suit" in low and (
        "money" in low
        or "loan" in low
        or "recovery" in low
        or "debt" in low
        or "contract" in low
        or "breach" in low
    ):
        return ("Money/Contract Suit", 1095, "Art 55/113 Limitation Act 1963 (3 years)")
    return ("Residuary / unspecified", 1095, "Art 113 Limitation Act 1963 (residuary, 3 years)")


def handle(payload: str) -> dict:
    """Detect start-date in payload, classify, and return Limitation Act 1963 deadline."""
    start = _detect_date(payload or "")
    category, period_days, article = _classify(payload or "")

    if start is not None:
        deadline = start + timedelta(days=period_days)
        days_remaining = (deadline - date.today()).days
        start_iso = start.isoformat()
        deadline_iso = deadline.isoformat()
    else:
        days_remaining = None
        start_iso = None
        deadline_iso = None

    return {
        "agent": "deadline_agent",
        "status": "v0.2 - Limitation Act 1963 period engine",
        "category": category,
        "article": article,
        "period": f"{period_days} days",
        "start_date": start_iso,
        "deadline": deadline_iso,
        "days_remaining": days_remaining,
        "note": "AI-generated period. Always verify the exact article and computation against the bare Limitation Act before relying.",
    }
