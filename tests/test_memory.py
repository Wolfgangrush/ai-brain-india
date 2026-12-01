"""Tests for retrospective session memory pseudonymisation and file permissions."""

import os
import stat

from aibrain_india.brain import memory


def test_log_interaction_pseudonymises_pii_and_sets_0600(monkeypatch, tmp_path):
    mem_dir = tmp_path / "memory"
    sessions_file = mem_dir / "sessions.jsonl"
    monkeypatch.setattr(memory, "MEMORY_DIR", mem_dir)
    monkeypatch.setattr(memory, "SESSIONS_FILE", sessions_file)

    memory.log_interaction(
        "Draft notice for my client Maria Gonzalez, PAN ABCPE1234F",
        {
            "intent": "drafting_need",
            "agent": "drafting_agent",
            "ok": True,
            "result": {"doc_type": "Notice for Mr. John Smith"},
        },
    )

    content = sessions_file.read_text(encoding="utf-8")
    assert "Maria Gonzalez" not in content
    assert "ABCPE1234F" not in content
    assert "John Smith" not in content
    assert "[PERSON_1]" in content
    assert "[PAN_1]" in content

    if os.name == "posix":
        assert stat.S_IMODE(sessions_file.stat().st_mode) == 0o600
