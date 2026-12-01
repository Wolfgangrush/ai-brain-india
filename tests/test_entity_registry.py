"""Tests verifying entity_registry performs no outbound Wikipedia network lookups."""

import urllib.request

from aibrain_india import entity_registry
from aibrain_india.entity_registry import EntityRegistry


def test_wikipedia_lookup_removed():
    assert not hasattr(entity_registry, "_wikipedia_lookup")


def test_research_makes_no_network_calls(monkeypatch, tmp_path):
    def _fail_urlopen(*args, **kwargs):
        raise AssertionError("entity_registry must not make outbound network calls")

    monkeypatch.setattr(urllib.request, "urlopen", _fail_urlopen)

    reg = EntityRegistry.load(tmp_path)
    out = reg.research("Ramesh")
    assert out["inferred_type"] == "unknown"
    assert out["confidence"] == 0.0
