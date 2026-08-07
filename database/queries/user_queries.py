"""User-related database helpers for BroApp."""

import bcrypt

from database.db_connection import execute_query

# 5.1 User Queries
def get_user_by_email(email, role):
    """Return a user matching the given email and role."""
    query = "SELECT * FROM users WHERE email = %s AND role = %s"
    results = execute_query(query, (email, role))
    return results[0] if results else None

def get_user_by_id(user_id):
    """Return a user row by primary key."""
    query = "SELECT * FROM users WHERE user_id = %s"
    results = execute_query(query, (user_id,))
    return results[0] if results else None

def get_user_by_email_any(email):
    """Return a user matching the given email regardless of role."""
    query = "SELECT * FROM users WHERE email = %s"
    results = execute_query(query, (email,))
    return results[0] if results else None

def create_user(name, email, password, role, city):
    """Create a new user and the matching role-specific detail row."""
    password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    query = "INSERT INTO users (name, email, password, role, city) VALUES (%s, %s, %s, %s, %s)"
    user_id = execute_query(query, (name, email, password, role, city), commit=True)
    if not user_id:
        return None
    
    # Also create entry in detail table
    if role == "buddy":
        execute_query("INSERT INTO buddy_details (buddy_id) VALUES (%s)", (user_id,), commit=True)
    elif role == "bro":
        execute_query("INSERT INTO bro_details (bro_id) VALUES (%s)", (user_id,), commit=True)
    elif role == "dude":
        execute_query("INSERT INTO dude_details (dude_id) VALUES (%s)", (user_id,), commit=True)
    return user_id

def get_all_users_by_role(role):
    """Return all users for the provided role."""
    query = "SELECT * FROM users WHERE role = %s"
    return execute_query(query, (role,))

def get_all_users_by_city(city):
    """Return all users currently assigned to the requested city."""
    query = "SELECT * FROM users WHERE city = %s"
    return execute_query(query, (city,))


def update_user_city(user_id, city):
    """Update a user's current city and return whether it changed."""
    result = execute_query(
        "UPDATE users SET city = %s WHERE user_id = %s",
        (city, user_id),
        commit=True,
    )
    return result is not None

def get_bro_details(bro_id):
    """Return the Bro-specific detail row for the given user."""
    query = "SELECT * FROM bro_details WHERE bro_id = %s"
    results = execute_query(query, (bro_id,))
    return results[0] if results else None

def get_buddy_details(buddy_id):
    """Return the Buddy-specific detail row for the given user."""
    query = "SELECT * FROM buddy_details WHERE buddy_id = %s"
    results = execute_query(query, (buddy_id,))
    return results[0] if results else None

def update_bro_rating(bro_id):
    """Recalculate and persist a Bro's average rating from reviews."""
    query = "SELECT AVG(rating) FROM reviews WHERE bro_id = %s"
    result = execute_query(query, (bro_id,))
    avg_rating = result[0]['AVG(rating)'] if result and result[0]['AVG(rating)'] else 0
    execute_query("UPDATE bro_details SET rating = %s WHERE bro_id = %s", (avg_rating, bro_id), commit=True)

def search_users(query, role):
    """Search users by name or email for the requested role."""
    sql = "SELECT * FROM users WHERE (name LIKE %s OR email LIKE %s) AND role = %s"
    params = (f"%{query}%", f"%{query}%", role)
    return execute_query(sql, params)

# 5.5 Notification Helpers
def create_notification(user_id, n_type, message):
    """Create a notification row for the given user."""
    query = "INSERT INTO notifications (user_id, type, message) VALUES (%s, %s, %s)"
    execute_query(query, (user_id, n_type, message), commit=True)

def get_notifications(user_id):
    """Return a user's notifications in reverse chronological order."""
    query = "SELECT * FROM notifications WHERE user_id = %s ORDER BY created_at DESC"
    return execute_query(query, (user_id,))

def mark_notification_read(notif_id):
    """Mark a single notification as read."""
    execute_query("UPDATE notifications SET is_read = 1 WHERE notif_id = %s", (notif_id,), commit=True)

def mark_all_notifications_read(user_id):
    """Mark every notification for a user as read."""
    execute_query("UPDATE notifications SET is_read = 1 WHERE user_id = %s", (user_id,), commit=True)

def get_unread_count(user_id):
    """Return the count of unread notifications for a user."""
    query = "SELECT COUNT(*) FROM notifications WHERE user_id = %s AND is_read = 0"
    result = execute_query(query, (user_id,))
    return result[0]['COUNT(*)'] if result else 0

# 5.7 Friends Functions
def add_friend(user_id, friend_id):
    """Create a friendship link when the user role allows it."""
    # Requirement: Only Buddy and Dude can have friends
    user = get_user_by_id(user_id)
    if user and user['role'] in ['buddy', 'dude']:
        query = "INSERT INTO friends (user_id, friend_id) VALUES (%s, %s)"
        execute_query(query, (user_id, friend_id), commit=True)

def remove_friend(user_id, friend_id):
    """Remove a friendship link between two users."""
    query = "DELETE FROM friends WHERE user_id = %s AND friend_id = %s"
    execute_query(query, (user_id, friend_id), commit=True)

def get_friends(user_id):
    """Return the users that the provided user has added as friends."""
    query = """
        SELECT u.* FROM users u 
        JOIN friends f ON u.user_id = f.friend_id 
        WHERE f.user_id = %s
    """
    return execute_query(query, (user_id,))

def is_friend(user_id, friend_id):
    """Return whether the two users are linked as friends."""
    query = "SELECT 1 FROM friends WHERE user_id = %s AND friend_id = %s"
    results = execute_query(query, (user_id, friend_id))
    return bool(results)
