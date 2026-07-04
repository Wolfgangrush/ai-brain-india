"""Acceptance tests for the terminal brain — classify → route → agent → render.

Owned by the integrator (not delegated): proves the terminal front door works
end-to-end and that every intent reaches a real (non-stub) agent.
"""

import io
from contextlib import redirect_stdout

from ailawfirm_india.brain.classifier import classify
from ailawfirm_india.brain.intents import Intent, AGENT_FOR_INTENT
from ailawfirm_india.brain.router import think
from ailawfirm_india.brain import repl


# --- routing spine --------------------------------------------------------


def test_every_intent_has_an_agent():
    # No intent may be unrouted.
    for intent in Intent:
        assert intent in AGENT_FOR_INTENT


def test_classifier_routes_the_six_domains():
    assert classify("validate AIR 1973 SC 1461") is Intent.CITATION_LOOKUP
    assert classify("tell me about Bombay High Court") is Intent.COURT_QUERY
    assert classify("draft an anticipatory bail application") is Intent.DRAFTING_NEED
    assert classify("limitation for HC appeal") is Intent.DEADLINE_CHECK
    assert classify("is 'best advocate in Mumbai' a Rule 36 problem") is Intent.COMPLIANCE_FLAG
    assert classify("order received in the Patil matter") is Intent.MATTER_UPDATE


# --- each agent returns a well-formed dict via the router -----------------


def _assert_ok(resp, agent):
    assert resp["ok"] is True, resp
    assert resp["agent"] == agent
    assert isinstance(resp["result"], dict)
    assert resp["result"].get("agent") == agent


def test_citation_agent_via_router():
    _assert_ok(think("validate AIR 1973 SC 1461"), "citation_agent")


def test_court_agent_via_router():
    _assert_ok(think("tell me about Bombay High Court"), "court_agent")


def test_drafting_agent_routes_bail():
    resp = think("draft an anticipatory bail application")
    _assert_ok(resp, "drafting_agent")
    assert "bail" in resp["result"]["suggested_skill"].lower()


def test_deadline_agent_computes_from_a_date():
    resp = think("limitation for HC appeal, decree dated 12-01-2026")
    _assert_ok(resp, "deadline_agent")
    r = resp["result"]
    assert r["period"] == "90 days"
    assert r["start_date"] == "2026-01-12"
    assert r["deadline"] == "2026-04-12"  # 12 Jan + 90 days
    assert "verify" in r["note"].lower()


def test_deadline_agent_without_a_date():
    resp = think("what is the limitation period for a money suit")
    r = resp["result"]
    assert r["deadline"] is None
    assert "3 years" in r["article"] or "1095" in r["period"]


def test_compliance_agent_flags_superlative_or_solicit():
    resp = think("we advertise as the best advocates — Rule 36 risk?")
    _assert_ok(resp, "compliance_agent")
    assert resp["result"]["flags"]  # at least one flag raised


def test_matter_agent_is_real_not_stub():
    resp = think("list matters")
    _assert_ok(resp, "matter_agent")
    # The real agent exposes an action; the old stub returned status "v0.1 stub".
    assert resp["result"]["status"] != "v0.1 stub"


# --- render + one-shot ask ------------------------------------------------


def test_render_produces_readable_text():
    out = repl.render(think("validate AIR 1973 SC 1461"))
    assert isinstance(out, str)
    assert "citation_agent" in out
    assert "intent:" in out


def test_render_handles_error_response():
    out = repl.render({"ok": False, "intent": "x", "agent": "y", "error": "boom"})
    assert "boom" in out


def test_run_ask_returns_zero_and_prints():
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = repl.run_ask("validate AIR 1973 SC 1461")
    assert rc == 0
    assert "citation_agent" in buf.getvalue()


def test_run_ask_empty_query_returns_one():
    assert repl.run_ask("   ") == 1
