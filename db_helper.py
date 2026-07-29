"""Small, CBSE-friendly MySQL helper functions for BroApp.

All values are passed separately from SQL through ``%s`` placeholders.  Table
and column names are controlled by the application and are validated before
being interpolated because MySQL does not support placeholders for identifiers.
"""

import re

import mysql.connector

from database.db_config import get_connection_settings


class DatabaseError(RuntimeError):
    """Raised when a database operation cannot be completed."""


_IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def get_connection(include_database=True):
    """Open and return a configured MySQL connection."""
    try:
        return mysql.connector.connect(
            **get_connection_settings(include_database=include_database)
        )
    except mysql.connector.Error as error:
        raise DatabaseError(
            "Could not connect to MySQL. Check that the server is running "
            "and the credentials are correct."
        ) from error


def _check_identifier(value):
    if not isinstance(value, str) or not _IDENTIFIER.fullmatch(value):
        raise ValueError(f"Invalid SQL identifier: {value!r}")
    return f"`{value}`"


def fetch_all(query, params=()):
    """Return all rows for a parameterized SELECT query."""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(query, params)
        return cursor.fetchall()
    except mysql.connector.Error as error:
        raise DatabaseError("Could not read data from MySQL.") from error
    finally:
        cursor.close()
        connection.close()


def fetch_one(query, params=()):
    """Return one row for a parameterized SELECT query, or ``None``."""
    rows = fetch_all(query, params)
    return rows[0] if rows else None


def add_record(table, values):
    """Insert one dictionary of values and return the new row id."""
    table_name = _check_identifier(table)
    if not values:
        raise ValueError("At least one value is required.")
    columns = list(values)
    column_names = ", ".join(_check_identifier(column) for column in columns)
    placeholders = ", ".join(["%s"] * len(columns))
    query = f"INSERT INTO {table_name} ({column_names}) VALUES ({placeholders})"
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute(query, tuple(values[column] for column in columns))
        connection.commit()
        return cursor.lastrowid
    except mysql.connector.Error as error:
        connection.rollback()
        raise DatabaseError("Could not add the record.") from error
    finally:
        cursor.close()
        connection.close()


def update_record(table, values, where, where_params=()):
    """Update matching rows and return the number of changed rows."""
    table_name = _check_identifier(table)
    if not values or not where:
        raise ValueError("Update values and a WHERE clause are required.")
    assignments = ", ".join(
        f"{_check_identifier(column)} = %s" for column in values
    )
    query = f"UPDATE {table_name} SET {assignments} WHERE {where}"
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute(query, tuple(values.values()) + tuple(where_params))
        connection.commit()
        return cursor.rowcount
    except mysql.connector.Error as error:
        connection.rollback()
        raise DatabaseError("Could not update the record.") from error
    finally:
        cursor.close()
        connection.close()


def delete_record(table, where, params=()):
    """Delete matching rows and return the number of deleted rows."""
    table_name = _check_identifier(table)
    if not where:
        raise ValueError("A WHERE clause is required for delete operations.")
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute(f"DELETE FROM {table_name} WHERE {where}", params)
        connection.commit()
        return cursor.rowcount
    except mysql.connector.Error as error:
        connection.rollback()
        raise DatabaseError("Could not delete the record.") from error
    finally:
        cursor.close()
        connection.close()


def execute(query, params=(), commit=False):
    """Compatibility helper for existing app queries."""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(query, params)
        if commit:
            connection.commit()
            return cursor.lastrowid
        return cursor.fetchall()
    except mysql.connector.Error as error:
        if commit:
            connection.rollback()
        raise DatabaseError("Could not complete the database operation.") from error
    finally:
        cursor.close()
        connection.close()


def add_task(title, category, description, city, pickup_location,
             drop_location, urgency_level, budget, contact_num, created_by):
    """Add one outsourced service request and return its id."""
    return add_record("tasks", {
        "title": title,
        "category": category,
        "description": description,
        "city": city,
        "pickup_location": pickup_location,
        "drop_location": drop_location,
        "urgency_level": urgency_level,
        "budget": budget,
        "contact_num": contact_num,
        "created_by": created_by,
    })


def get_tasks(city=None, created_by=None, assigned_to=None, status=None):
    """Fetch tasks with optional parameterized filters."""
    conditions = []
    params = []
    if city is not None:
        conditions.append("city = %s")
        params.append(city)
    if created_by is not None:
        conditions.append("created_by = %s")
        params.append(created_by)
    if assigned_to is not None:
        conditions.append("assigned_to = %s")
        params.append(assigned_to)
    if status is not None:
        conditions.append("status = %s")
        params.append(status)
    where = f" WHERE {' AND '.join(conditions)}" if conditions else ""
    return fetch_all(f"SELECT * FROM tasks{where} ORDER BY created_at DESC", tuple(params))


def update_task_status(task_id, status, assigned_to=None):
    """Update a task status and optionally assign a Bro."""
    values = {"status": status}
    if assigned_to is not None:
        values["assigned_to"] = assigned_to
    return update_record("tasks", values, "task_id = %s", (task_id,))
