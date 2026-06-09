import mysql.connector
from database.db_config import get_connection_settings


def get_connection(include_database=True):
    """
    Returns a MySQL connection object using credentials from db_config.py.
    """
    try:
        conn = mysql.connector.connect(**get_connection_settings(include_database=include_database))
        return conn
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None


def get_server_connection():
    return get_connection(include_database=False)

def close_connection(conn, cursor=None):
    """
    Safely closes the connection and cursor.
    """
    if cursor:
        cursor.close()
    if conn and conn.is_connected():
        conn.close()

def execute_query(query, params=None, commit=False):
    """
    Utility function to execute a query and optionally commit changes.
    """
    conn = get_connection()
    if not conn:
        return None
    
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(query, params)
        if commit:
            conn.commit()
            result = cursor.lastrowid
        else:
            result = cursor.fetchall()
        return result
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")
        return None
    finally:
        cursor.close()
        conn.close()
