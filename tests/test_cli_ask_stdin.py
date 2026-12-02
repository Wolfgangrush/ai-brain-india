"""Tests for `aibrain_india.cli` ask command stdin and positional input."""

import io
import sys

from aibrain_india import cli
from aibrain_india.brain import repl


def test_cli_ask_reads_stdin_when_dash_passed(monkeypatch):
    captured = []
    monkeypatch.setattr(repl, "run_ask", lambda q: captured.append(q) or 0)
    monkeypatch.setattr(sys, "argv", ["aibrain-india", "ask", "-"])
    monkeypatch.setattr(sys, "stdin", io.StringIO('validate "AIR 1973 SC 1461" $(id) `uname`'))

    cli.main()

    assert captured == ['validate "AIR 1973 SC 1461" $(id) `uname`']


def test_cli_ask_reads_stdin_when_no_query_args_and_non_tty(monkeypatch):
    captured = []
    monkeypatch.setattr(repl, "run_ask", lambda q: captured.append(q) or 0)
    monkeypatch.setattr(sys, "argv", ["aibrain-india", "ask"])
    monkeypatch.setattr(sys, "stdin", io.StringIO("  limitation for intra-court appeal \n"))

    cli.main()

    assert captured == ["limitation for intra-court appeal"]


def test_cli_ask_preserves_positional_query_args(monkeypatch):
    captured = []
    monkeypatch.setattr(repl, "run_ask", lambda q: captured.append(q) or 0)
    monkeypatch.setattr(
        sys, "argv", ["aibrain-india", "ask", "validate", "AIR", "1973", "SC", "1461"]
    )

    cli.main()

    assert captured == ["validate AIR 1973 SC 1461"]
