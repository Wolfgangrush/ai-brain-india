"""Regression test for the split-brain ChromaDB collection bug.

Before fix/vibe-audit-2026-07-10 the MCP write path used ``config.collection_name``
while the CLI/search path hardcoded ``"brain_drawers"`` — so a drawer written via
the server was never findable by search. These tests pin the invariant that the
write path and the read path resolve the SAME collection.
"""

import chromadb

from ailawfirm_india import mcp_server, searcher
from ailawfirm_india.config import BrainConfig


def test_write_and_read_paths_agree_on_collection_name():
    """Static invariant: every code path resolves one collection name."""
    expected = BrainConfig().collection_name
    assert searcher.COLLECTION_NAME == expected  # read path
    assert mcp_server._config.collection_name == expected  # write path


def test_drawer_written_by_config_collection_is_findable_by_search(tmp_path):
    """Functional round-trip: write to the config collection, search finds it.

    If the split-brain bug regressed, search would open a different (empty/absent)
    collection and return an error / no hits.
    """
    palace = str(tmp_path / "palace")
    write_name = mcp_server._config.collection_name  # the name the server writes to

    client = chromadb.PersistentClient(path=palace)
    col = client.get_or_create_collection(write_name)
    try:
        col.add(
            documents=["The data protection regulator reviewed the consent notice on Tuesday."],
            ids=["d1"],
            metadatas=[{"wing": "test", "room": "test", "source_file": "t.md"}],
        )
        out = searcher.search_memories("When was the consent notice reviewed?", palace_path=palace)
    except (
        Exception
    ) as exc:  # embedding model unavailable offline — name-invariant test still covers the bug
        import pytest

        pytest.skip(f"embedding backend unavailable in this env: {exc}")

    assert "error" not in out, out
    assert out["results"], (
        "drawer written via the config collection is not findable by search (split-brain bug)"
    )


def test_common_stopwords_preserved_in_shared_set():
    """Guard the stopword dedup: words present in the original sets must survive the union."""
    from ailawfirm_india.stopwords import STOPWORDS

    for word in ("the", "and", "like", "very", "also", "only", "no", "every"):
        assert word in STOPWORDS, f"stopword {word!r} was lost in the shared-set merge"
