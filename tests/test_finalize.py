"""Tests for cross-platform pandoc invocation in aibrain_india.finalize."""

import os

from aibrain_india import finalize


def test_finalize_omits_nice_on_windows(monkeypatch, tmp_path):
    (tmp_path / "draft.md").write_text("# Draft\n", encoding="utf-8")
    cmds = []

    monkeypatch.setattr(
        finalize.shutil, "which", lambda name: "pandoc" if name == "pandoc" else None
    )
    monkeypatch.setattr(finalize.subprocess, "call", lambda cmd: cmds.append(cmd) or 0)

    class _WindowsOs:  # patch only finalize's view of os; faking os.name globally breaks pathlib
        name = "nt"

        def __getattr__(self, attr):
            return getattr(os, attr)

    monkeypatch.setattr(finalize, "os", _WindowsOs())

    rc = finalize.finalize_matter(str(tmp_path))
    assert rc == 0
    assert len(cmds) == 1
    assert cmds[0][0] == "pandoc"
    assert "nice" not in cmds[0]


def test_finalize_uses_nice_on_posix(monkeypatch, tmp_path):
    (tmp_path / "draft.md").write_text("# Draft\n", encoding="utf-8")
    cmds = []

    monkeypatch.setattr(
        finalize.shutil, "which", lambda name: "/usr/bin/pandoc" if name == "pandoc" else None
    )
    monkeypatch.setattr(finalize.subprocess, "call", lambda cmd: cmds.append(cmd) or 0)
    monkeypatch.setattr(finalize.os, "name", "posix")

    rc = finalize.finalize_matter(str(tmp_path))
    assert rc == 0
    assert len(cmds) == 1
    assert cmds[0][:3] == ["nice", "-n", "10"]
    assert cmds[0][3] == "pandoc"
