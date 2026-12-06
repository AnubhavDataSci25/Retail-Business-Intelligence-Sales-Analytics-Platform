import os
from pathlib import Path
import psycopg2
from psycopg2 import sql


def load_env_file(env_path: Path = Path(".env")) -> None:
    """Load key=value pairs from .env into os.environ if not already set."""
    if not env_path.exists():
        raise FileNotFoundError(
            f"Missing '{env_path}'. Copy '.env.example' to '.env' and set PGPASSWORD."
        )
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


def create_database() -> None:
    """Create the target PostgreSQL database if it does not already exist."""
    load_env_file()
    host = os.environ.get("PGHOST", "localhost")
    port = os.environ.get("PGPORT", "5432")
    user = os.environ.get("PGUSER", "postgres")
    password = os.environ["PGPASSWORD"]
    target_db = os.environ.get("PGDATABASE", "olist_bi")

    conn = psycopg2.connect(
        host=host, port=port, user=user, password=password, dbname="postgres"
    )
    conn.autocommit = True
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT 1 FROM pg_database WHERE datname = %s;", (target_db,))
            exists = cur.fetchone() is not None
            if exists:
                print(f"Database '{target_db}' already exists.")
            else:
                cur.execute(sql.SQL("CREATE DATABASE {};").format(sql.Identifier(target_db)))
                print(f"Database '{target_db}' created successfully.")
    finally:
        conn.close()

    # Verify connection to the target database
    verify_conn = psycopg2.connect(
        host=host, port=port, user=user, password=password, dbname=target_db
    )
    try:
        with verify_conn.cursor() as cur:
            cur.execute("SELECT current_database(), version();")
            db_name, version = cur.fetchone()
            print(f"Connected to '{db_name}': {version.split(',')[0]}")
    finally:
        verify_conn.close()


if __name__ == "__main__":
    create_database()
