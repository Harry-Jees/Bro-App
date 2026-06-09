import os
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def _load_credentials_file():
    credentials_path = Path(
        os.environ.get(
            "BROAPP_CREDENTIALS_FILE",
            Path(__file__).resolve().parents[1] / "credentials.txt",
        )
    )
    credentials = {}

    if not credentials_path.exists():
        return credentials

    for raw_line in credentials_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        credentials[key.strip()] = value.strip().strip('"').strip("'")

    return credentials


def _get_setting(key, default=None):
    env_key = f"BROAPP_{key}"
    file_credentials = _load_credentials_file()
    return os.environ.get(env_key, file_credentials.get(key, default))


DB_HOST = _get_setting("DB_HOST", "localhost")
DB_PORT = int(_get_setting("DB_PORT", "3306"))
DB_USER = _get_setting("DB_USER", "root")
DB_PASSWORD = _get_setting("DB_PASSWORD", "")
DB_NAME = _get_setting("DB_NAME", "bro_app")


def get_connection_settings(include_database=True):
    settings = {
        "host": DB_HOST,
        "port": DB_PORT,
        "user": DB_USER,
        "password": DB_PASSWORD,
    }
    if include_database and DB_NAME:
        settings["database"] = DB_NAME
    return settings
