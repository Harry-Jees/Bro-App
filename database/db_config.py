from pathlib import Path


def _load_credentials():
    credentials_path = Path(__file__).resolve().parents[1] / "credentials.txt"
    credentials = {}

    if not credentials_path.exists():
        raise FileNotFoundError(
            f"Missing MySQL credentials file: {credentials_path}. "
            "Create credentials.txt with DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, and DB_NAME."
        )

    for raw_line in credentials_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        credentials[key.strip()] = value.strip()

    return credentials


_credentials = _load_credentials()

DB_HOST = _credentials.get("DB_HOST", "127.0.0.1")
DB_PORT = int(_credentials.get("DB_PORT", "3306"))
DB_USER = _credentials.get("DB_USER", "root")
DB_PASSWORD = _credentials.get("DB_PASSWORD", "")
DB_NAME = _credentials.get("DB_NAME", "broapp")
