import os

import yaml
from dotenv import load_dotenv

class Config:

    def __init__(self, config_path: str = "config.yaml", env_path: str = ".env"):
        load_dotenv(env_path)
        with open(config_path, "r", encoding="utf-8") as f:
            self._data = yaml.safe_load(f)

    def get(self, dotted_key: str, default=None):

        node = self._data
        for part in dotted_key.split("."):
            if not isinstance(node, dict) or part not in node:
                return default
            node = node[part]
        return node

    @staticmethod
    def api_key(name: str) -> str:

        key = os.environ.get(name)
        if not key:
            raise RuntimeError(
                f"Missing {name}. Copy .env.example to .env and set it."
            )
        return key
