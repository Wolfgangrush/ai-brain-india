"""Tests for specialist system prompts in aibrain_india.brain.specialists."""

from aibrain_india.brain.specialists import SPECIALIST_PROMPTS


def test_deadline_specialist_cites_cpc_148_and_151_not_119():
    prompt = SPECIALIST_PROMPTS["deadline_check"]
    assert "119" not in prompt
    assert "Section 5" in prompt
    assert "Section 148" in prompt
    assert "Section 151" in prompt
