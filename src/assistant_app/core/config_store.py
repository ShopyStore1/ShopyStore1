import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

from assistant_app.models.config import AppConfig
from assistant_app.security.vault import EncryptedVault, VaultConfig


class ConfigStore:
    """Handles persisted configuration and encrypted secrets."""

    def __init__(self, base_dir: Path) -> None:
        self._base_dir = base_dir
        self._config_path = base_dir / "config.json"
        self._vault = EncryptedVault(
            VaultConfig(
                vault_path=base_dir / "vault.enc",
                salt_path=base_dir / "vault.salt",
            )
        )

    def load_config(self) -> AppConfig:
        if not self._config_path.exists():
            return AppConfig()
        data = json.loads(self._config_path.read_text(encoding="utf-8"))
        return AppConfig(**data)

    def save_config(self, config: AppConfig) -> None:
        self._base_dir.mkdir(parents=True, exist_ok=True)
        self._config_path.write_text(json.dumps(asdict(config), indent=2), encoding="utf-8")

    def save_secrets(self, payload: dict[str, Any], master_password: str) -> None:
        self._vault.save(payload, master_password)

    def load_secrets(self, master_password: str) -> dict[str, Any]:
        return self._vault.load(master_password)
