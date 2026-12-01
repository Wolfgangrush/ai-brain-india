"""Tests for BrainConfig properties, legacy migration, and legal domain defaults."""

from aibrain_india.config import (
    DEFAULT_HALL_KEYWORDS,
    DEFAULT_TOPIC_WINGS,
    BrainConfig,
    _legacy_config_dir,
    _migrate_legacy_config_dir,
)


def test_brain_config_exposes_config_dir_property(tmp_path):
    cfg = BrainConfig(config_dir=tmp_path)
    assert cfg.config_dir == tmp_path


def test_legacy_config_dir_handles_windows_and_posix_separators():
    win_legacy = _legacy_config_dir(r"C:\Users\advocate\.aibrain-india")
    assert str(win_legacy) == r"C:\Users\advocate\.ailawfirm-india"

    posix_legacy = _legacy_config_dir("/home/advocate/.aibrain-india")
    assert str(posix_legacy) == "/home/advocate/.ailawfirm-india"


def test_migrate_legacy_config_dir_moves_existing_dir(tmp_path):
    legacy = tmp_path / ".ailawfirm-india"
    legacy.mkdir()
    (legacy / "config.json").write_text("{}", encoding="utf-8")
    target = tmp_path / ".aibrain-india"

    result = _migrate_legacy_config_dir(target)
    assert result == target
    assert target.is_dir()
    assert (target / "config.json").exists()
    assert not legacy.exists()


def test_default_wings_reflect_legal_practice_domains():
    for non_legal in ("emotions", "consciousness", "family"):
        assert non_legal not in DEFAULT_TOPIC_WINGS
    for legal_wing in ("pleadings", "correspondence", "orders", "evidence"):
        assert legal_wing in DEFAULT_TOPIC_WINGS
        assert legal_wing in DEFAULT_HALL_KEYWORDS
