"""
AI Brain India configuration system.

Priority: env vars (AIBRAIN_INDIA_*) > config file (~/.aibrain-india/config.json) > defaults

Note: env var names changed from BRAIN_* (inherited from upstream) to
AIBRAIN_INDIA_* to avoid colliding with a user's existing Brain install.
"""

import json
import os
import re
from pathlib import Path

DEFAULT_PALACE_PATH = os.path.expanduser("~/.aibrain-india/palace")
DEFAULT_COLLECTION_NAME = "aibrain_india_drawers"

DEFAULT_TOPIC_WINGS = [
    "pleadings",
    "correspondence",
    "orders",
    "evidence",
    "research",
    "compliance",
    "deadlines",
]

DEFAULT_HALL_KEYWORDS = {
    "pleadings": [
        "plaint",
        "written statement",
        "petition",
        "affidavit",
        "rejoinder",
        "reply",
        "prayer",
        "memo",
        "appeal",
        "application",
    ],
    "correspondence": [
        "notice",
        "letter",
        "email",
        "client",
        "opposing",
        "counsel",
        "instruction",
        "advisory",
    ],
    "orders": [
        "order",
        "judgment",
        "decree",
        "interim",
        "stay",
        "injunction",
        "bail",
        "award",
        "directions",
    ],
    "evidence": [
        "exhibit",
        "document",
        "witness",
        "deposition",
        "affidavit of evidence",
        "cross-examination",
        "annexure",
        "record",
    ],
    "research": [
        "citation",
        "precedent",
        "statute",
        "section",
        "article",
        "judgment",
        "ratio",
        "holding",
    ],
    "compliance": [
        "rule 36",
        "bci",
        "dpdp",
        "consent",
        "privacy",
        "confidentiality",
        "ethics",
        "engagement",
    ],
    "deadlines": [
        "limitation",
        "hearing",
        "adjournment",
        "due date",
        "filing",
        "condonation",
        "next date",
    ],
}


def _legacy_config_dir(new_dir):
    """Resolve the pre-2026-08-25 ``.ailawfirm-*`` sibling path across OS separators."""
    p = Path(new_dir)
    if p.name.startswith(".aibrain-"):
        return p.with_name(".ailawfirm-" + p.name[len(".aibrain-") :])
    return Path(re.sub(r"([/\\])\.aibrain-", r"\1.ailawfirm-", str(new_dir)))


def _migrate_legacy_config_dir(new_dir):
    """Move a pre-2026-08-25 ``~/.ailawfirm-*`` directory to its ``~/.aibrain-*`` name.

    The package was renamed away from "ailawfirm" on 2026-08-25. Anyone already
    running an earlier build has their matters, config and audit log in the old
    directory. Renaming the code without moving the data would silently present
    them with an empty brain, so the move happens once, automatically, and only
    when the new location does not yet exist. If anything goes wrong the old
    directory is left exactly where it is and the new one is simply created
    empty — losing data is never an acceptable failure mode here.
    """
    new_dir = Path(new_dir)
    if new_dir.exists():
        return new_dir
    legacy = _legacy_config_dir(new_dir)
    if legacy != new_dir and legacy.is_dir():
        try:
            legacy.rename(new_dir)
            print(f"  [migrated] {legacy}  ->  {new_dir}")
        except OSError:
            return legacy
    return new_dir


class BrainConfig:
    """Configuration manager for Brain.

    Load order: env vars > config file > defaults.
    """

    def __init__(self, config_dir=None):
        """Initialize config.

        Args:
            config_dir: Override config directory (useful for testing).
                        Defaults to ~/.aibrain-india.
        """
        self._config_dir = (
            Path(config_dir)
            if config_dir
            else _migrate_legacy_config_dir(os.path.expanduser("~/.aibrain-india"))
        )
        self._config_file = self._config_dir / "config.json"
        self._people_map_file = self._config_dir / "people_map.json"
        self._file_config = {}

        if self._config_file.exists():
            try:
                with open(self._config_file, "r") as f:
                    self._file_config = json.load(f)
            except (json.JSONDecodeError, OSError):
                self._file_config = {}

    @property
    def config_dir(self):
        """Path to the configuration directory."""
        return self._config_dir

    @property
    def palace_path(self):
        """Path to the memory palace data directory."""
        env_val = os.environ.get("AIBRAIN_INDIA_PALACE_PATH")
        if env_val:
            return env_val
        return self._file_config.get("palace_path", DEFAULT_PALACE_PATH)

    @property
    def collection_name(self):
        """ChromaDB collection name."""
        return self._file_config.get("collection_name", DEFAULT_COLLECTION_NAME)

    @property
    def people_map(self):
        """Mapping of name variants to canonical names."""
        if self._people_map_file.exists():
            try:
                with open(self._people_map_file, "r") as f:
                    return json.load(f)
            except (json.JSONDecodeError, OSError):
                pass
        return self._file_config.get("people_map", {})

    @property
    def topic_wings(self):
        """List of topic wing names."""
        return self._file_config.get("topic_wings", DEFAULT_TOPIC_WINGS)

    @property
    def hall_keywords(self):
        """Mapping of hall names to keyword lists."""
        return self._file_config.get("hall_keywords", DEFAULT_HALL_KEYWORDS)

    def init(self):
        """Create config directory and write default config.json if it doesn't exist."""
        self._config_dir.mkdir(parents=True, exist_ok=True)
        if not self._config_file.exists():
            default_config = {
                "palace_path": DEFAULT_PALACE_PATH,
                "collection_name": DEFAULT_COLLECTION_NAME,
                "topic_wings": DEFAULT_TOPIC_WINGS,
                "hall_keywords": DEFAULT_HALL_KEYWORDS,
            }
            with open(self._config_file, "w") as f:
                json.dump(default_config, f, indent=2)
        return self._config_file

    def save_people_map(self, people_map):
        """Write people_map.json to config directory.

        Args:
            people_map: Dict mapping name variants to canonical names.
        """
        self._config_dir.mkdir(parents=True, exist_ok=True)
        with open(self._people_map_file, "w") as f:
            json.dump(people_map, f, indent=2)
        return self._people_map_file
