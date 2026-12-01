"""Tests for split_mega_files configuration path."""

from aibrain_india import split_mega_files
from aibrain_india.config import BrainConfig


def test_known_names_path_uses_aibrain_india_config_dir():
    assert ".brain" not in split_mega_files._KNOWN_NAMES_PATH.parts
    assert split_mega_files._KNOWN_NAMES_PATH.name == "known_names.json"
    assert split_mega_files._KNOWN_NAMES_PATH == BrainConfig().config_dir / "known_names.json"
