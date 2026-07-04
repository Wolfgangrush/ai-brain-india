"""
matter_agent — local matter tracker for an Indian advocate (v0.2).

v0.2: persists matters in a local JSON file at ~/.ailawfirm-india/matters.json.
      Pure stdlib; nothing leaves the machine.

PROVENANCE: LOCAL_ONLY — no network, no API key, no third-party deps.
"""

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

_STORE_PATH = Path(os.path.expanduser("~/.ailawfirm-india/matters.json"))

_LIST_TRIGGERS = ("list matters", "show matters", "my matters", "all matters")
_UPSERT_TRIGGERS = ("add matter", "new matter", "update matter")

# Lookup patterns — order matters; first match wins.
_LOOKUP_PATTERNS = [
    re.compile(r"\bstatus\s+of\s+(.+)", re.IGNORECASE | re.DOTALL),
    re.compile(r"\babout\s+(.+)", re.IGNORECASE | re.DOTALL),
    re.compile(r"\bmatter\s+(?![:\-])(.+)", re.IGNORECASE | re.DOTALL),
]


def _now_iso() -> str:
    """UTC timestamp, ISO-8601, second precision."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _load() -> dict:
    """Read the on-disk store. Never raises; returns {"matters": []} on any failure."""
    try:
        if not _STORE_PATH.exists():
            return {"matters": []}
        with _STORE_PATH.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or not isinstance(data.get("matters"), list):
            return {"matters": []}
        cleaned = []
        for m in data["matters"]:
            if isinstance(m, dict) and isinstance(m.get("name"), str):
                cleaned.append(
                    {
                        "name": m["name"],
                        "note": m.get("note", "") if isinstance(m.get("note"), str) else "",
                        "updated": m.get("updated", "")
                        if isinstance(m.get("updated"), str)
                        else "",
                    }
                )
        return {"matters": cleaned}
    except (OSError, ValueError):
        return {"matters": []}


def _save(data: dict) -> None:
    """Write the on-disk store (atomic-ish). Never raises on bad data."""
    try:
        _STORE_PATH.parent.mkdir(parents=True, exist_ok=True)
        tmp = _STORE_PATH.with_suffix(".json.tmp")
        with tmp.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp, _STORE_PATH)
        return
    except OSError:
        pass
    try:
        _STORE_PATH.parent.mkdir(parents=True, exist_ok=True)
        with _STORE_PATH.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except OSError:
        pass


def _split_name_note(rest: str) -> tuple:
    """From the text after an upsert trigger, split into (name, note)."""
    if not rest:
        return "", ""
    rest = rest.strip()
    # A leading ':' / '-' is almost always the keyword separator, not a name boundary.
    while rest and rest[:1] in (":", "-"):
        rest = rest[1:].strip()
    if not rest:
        return "", ""
    for sep in (":", "-", "\n"):
        idx = rest.find(sep)
        if idx != -1:
            name = rest[:idx].rstrip()
            if name:
                note = "" if sep == "\n" else rest[idx + 1 :].strip()
                return name, note
    return rest, ""


def _try_extract_upsert(text: str) -> dict:
    """Try to extract {name, note} from text. Returns None if no upsert trigger matched."""
    lower = text.lower()
    rest = ""
    for trig in _UPSERT_TRIGGERS:
        idx = lower.find(trig)
        if idx != -1:
            rest = text[idx + len(trig) :]
            break
    else:
        m = re.search(r"\bmatter\s*[:\-]\s*(.+)", text, re.IGNORECASE | re.DOTALL)
        if m:
            rest = m.group(1)
    if not rest or not rest.strip():
        return None
    name, note = _split_name_note(rest)
    if not name:
        return None
    return {"name": name, "note": note, "updated": _now_iso()}


def _is_upsert(text: str) -> bool:
    """True if text contains an upsert trigger (cheap precheck before extraction)."""
    lower = text.lower()
    if any(lower.startswith(t) for t in _UPSERT_TRIGGERS):
        return True
    if any(t in lower for t in _UPSERT_TRIGGERS):
        return True
    if "matter:" in lower or "matter -" in lower or bool(re.search(r"\bmatter\s*[:\-]", lower)):
        return True
    return False


def _find_by_substring(needle: str, data: dict) -> dict:
    """Find the matter whose name best contains `needle` (case-insensitive)."""
    needle_lower = needle.strip().lower()
    best = None
    best_len = -1
    for m in data.get("matters", []):
        if not isinstance(m, dict):
            continue
        name = (m.get("name") or "").strip()
        if not name:
            continue
        if needle_lower in name.lower() and len(name) > best_len:
            best = m
            best_len = len(name)
    return best


def _known_names(data: dict) -> list:
    return [
        m["name"]
        for m in data.get("matters", [])
        if isinstance(m, dict) and isinstance(m.get("name"), str)
    ]


def handle(payload: str) -> dict:
    """Route the payload to list / upsert / lookup / fallback."""
    text = payload.strip() if isinstance(payload, str) else ""
    lower = text.lower()
    data = _load()

    base = {
        "agent": "matter_agent",
        "status": "v0.2 - local JSON matter store",
    }

    # 1. LIST
    if any(t in lower for t in _LIST_TRIGGERS):
        matters = data.get("matters", [])
        return {
            **base,
            "action": "list",
            "matters": matters,
            "note": f"{len(matters)} matter(s) on file.",
        }

    # 2. UPSERT
    if _is_upsert(text):
        new = _try_extract_upsert(text)
        if new is not None:
            matters = data.setdefault("matters", [])
            saved = None
            for existing in matters:
                if (
                    isinstance(existing, dict)
                    and existing.get("name", "").lower() == new["name"].lower()
                ):
                    existing["name"] = new["name"]
                    if new["note"]:
                        existing["note"] = new["note"]
                    existing["updated"] = new["updated"]
                    saved = existing
                    break
            if saved is None:
                matters.append(new)
                saved = new
            _save(data)
            return {
                **base,
                "action": "upsert",
                "matter": saved,
                "note": f"Saved matter '{saved['name']}'.",
            }
        # Upsert trigger matched but extraction failed → fall through.
        # (do NOT try lookup — it's almost certainly a malformed upsert.)

    # 3. LOOKUP
    for pat in _LOOKUP_PATTERNS:
        m = pat.search(text)
        if not m:
            continue
        query = (m.group(1) or "").strip().rstrip("?.!").strip()
        for sep in (":", "-", "\n"):
            idx = query.find(sep)
            if idx != -1:
                query = query[:idx].strip()
                break
        if not query:
            continue
        hit = _find_by_substring(query, data)
        if hit:
            return {
                **base,
                "action": "lookup",
                "matter": hit,
                "note": f"Found matter '{hit['name']}'.",
            }
        return {
            **base,
            "action": "lookup",
            "matter": None,
            "known": _known_names(data),
            "note": f"No matter matches '{query}'. Known matters listed.",
        }

    # 4. FALLBACK
    return {
        **base,
        "action": "none",
        "matter": None,
        "known": _known_names(data),
        "note": (
            "No matter command recognised. Try 'list matters', "
            "'add matter <name> - <note>', or 'status of <name>'."
        ),
    }
