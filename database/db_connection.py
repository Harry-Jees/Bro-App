"""Database connection helpers for BroApp."""

from db_helper import DatabaseError, execute as _execute, get_connection as _get_connection


_last_error = None


def get_connection(include_database=True):
    """Return a configured MySQL connection or ``None`` on failure."""
    """
    Returns a MySQL connection object using credentials from db_config.py.
    """
    try:
        return _get_connection(include_database=include_database)
    except DatabaseError as error:
        print(f"Database connection error: {error}")
        return None


def get_server_connection():
    """Return a MySQL connection without selecting the application database."""
    return get_connection(include_database=False)

def close_connection(conn, cursor=None):
    """Close a connection and cursor safely when they are present."""
    """
    Safely closes the connection and cursor.
    """
    if cursor:
        cursor.close()
    if conn and conn.is_connected():
        conn.close()

def execute_query(query, params=None, commit=False):
    """Execute a query and optionally commit changes for the app layer."""
    global _last_error
    _last_error = None
    try:
        return _execute(query, params or (), commit=commit)
    except DatabaseError as error:
        _last_error = error
        print(f"Database error: {error}")
        return None


def get_last_error():
    """Return the most recent query error for user-facing UI handling."""
    return _last_error
