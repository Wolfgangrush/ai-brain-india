"""Tests for deadline_agent limitation classification and date parsing."""

from aibrain_india.agents.deadline_agent import handle


def test_high_court_regular_appeal_is_90_days_art_116():
    res = handle("appeal to High Court against decree dated 01-01-2026")
    assert res["period"] == "90 days"
    assert "Art 116" in res["article"]
    assert "117" not in res["article"]
    assert res["start_date"] == "2026-01-01"


def test_intra_court_letters_patent_appeal_is_30_days_art_117():
    for query in (
        "Letters Patent Appeal to High Court dated 01-01-2026",
        "intra-court appeal to High Court dated 01-01-2026",
        "LPA against order dated 01-01-2026",
    ):
        res = handle(query)
        assert res["period"] == "30 days", query
        assert "Art 117" in res["article"], query
        assert res["start_date"] == "2026-01-01", query
        assert res["deadline"] == "2026-01-31", query


def test_mm_dd_yyyy_date_falls_back_gracefully():
    res = handle("appeal to High Court order dated 12/25/2026")
    assert res["start_date"] == "2026-12-25"
    assert res["deadline"] == "2027-03-25"


def test_invalid_calendar_date_does_not_crash():
    for query in (
        "appeal to High Court order dated 31/02/2026",
        "appeal to High Court order dated 31 Feb 2026",
    ):
        res = handle(query)
        assert res["start_date"] is None
        assert res["deadline"] is None
        assert res["days_remaining"] is None


def test_dd_mm_yyyy_precedence_preserved():
    res = handle("appeal to High Court order dated 12-01-2026")
    assert res["start_date"] == "2026-01-12"
