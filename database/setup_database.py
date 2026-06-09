from pathlib import Path
import argparse
import re
import sys

if __package__ in (None, ""):
    sys.path.append(str(Path(__file__).resolve().parents[1]))

from database.db_config import DB_NAME
from database.db_connection import get_server_connection, get_connection


def _split_sql_statements(sql_text):
    cleaned_lines = []
    for raw_line in sql_text.splitlines():
        line = re.sub(r"--.*$", "", raw_line).strip()
        if not line:
            continue
        cleaned_lines.append(line)

    statements = []
    current = []
    in_string = False
    string_char = ""

    for character in "\n".join(cleaned_lines):
        if character in ("'", '"'):
            if not in_string:
                in_string = True
                string_char = character
            elif string_char == character:
                in_string = False
        if character == ";" and not in_string:
            statement = "".join(current).strip()
            if statement:
                statements.append(statement)
            current = []
        else:
            current.append(character)

    tail = "".join(current).strip()
    if tail:
        statements.append(tail)

    return statements


def _execute_sql_file(connection, schema_path):
    sql_text = schema_path.read_text(encoding="utf-8")
    statements = _split_sql_statements(sql_text)
    cursor = connection.cursor()

    try:
        for statement in statements:
            cursor.execute(statement)
        connection.commit()
    finally:
        cursor.close()


def _ensure_database_exists():
    server_connection = get_server_connection()
    if not server_connection:
        raise RuntimeError("Could not connect to the MySQL server.")

    cursor = server_connection.cursor()
    try:
        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` "
            "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
        )
        server_connection.commit()
    finally:
        cursor.close()
        server_connection.close()


def _verify_tables(expected_tables):
    connection = get_connection()
    if not connection:
        raise RuntimeError("Could not reconnect to the application database.")

    cursor = connection.cursor()
    try:
        cursor.execute(
            """
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = %s
            ORDER BY table_name
            """,
            (DB_NAME,),
        )
        found_tables = {row[0] for row in cursor.fetchall()}
    finally:
        cursor.close()
        connection.close()

    missing_tables = [table for table in expected_tables if table not in found_tables]
    if missing_tables:
        raise RuntimeError(f"Missing tables after setup: {', '.join(missing_tables)}")


def main():
    parser = argparse.ArgumentParser(description="Create the BroApp MySQL database and tables.")
    parser.add_argument(
        "--schema",
        default=Path(__file__).with_name("schema.sql"),
        type=Path,
        help="Path to the schema SQL file.",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Verify that the expected tables were created.",
    )
    args = parser.parse_args()

    if not args.schema.exists():
        raise FileNotFoundError(f"Schema file not found: {args.schema}")

    _ensure_database_exists()

    connection = get_connection()
    if not connection:
        raise RuntimeError("Could not connect to the BroApp database.")

    try:
        _execute_sql_file(connection, args.schema)
    finally:
        connection.close()

    if args.verify:
        expected_tables = [
            "users",
            "buddy_details",
            "bro_details",
            "dude_details",
            "tasks",
            "chat_messages",
            "reviews",
            "notifications",
            "driver_requests",
            "friends",
            "pooling",
        ]
        _verify_tables(expected_tables)

    print(f"BroApp database `{DB_NAME}` is ready.")


if __name__ == "__main__":
    main()
