"""Chat-related database helpers for BroApp."""

from database.db_connection import execute_query

# 5.3 Chat Queries
def send_message(sender_id, receiver_id, message, task_id=None):
    """Store a chat message and optionally link it to a task."""
    query = "INSERT INTO chat_messages (sender_id, receiver_id, message, task_id) VALUES (%s, %s, %s, %s)"
    return execute_query(query, (sender_id, receiver_id, message, task_id), commit=True)

def get_messages(user1_id, user2_id):
    """Return the full message history between two users."""
    query = """
        SELECT * FROM chat_messages 
        WHERE (sender_id = %s AND receiver_id = %s) 
           OR (sender_id = %s AND receiver_id = %s)
        ORDER BY sent_at ASC
    """
    return execute_query(query, (user1_id, user2_id, user2_id, user1_id))

def get_task_chat(task_id):
    """Return all chat messages tied to a task in chronological order."""
    query = "SELECT * FROM chat_messages WHERE task_id = %s ORDER BY sent_at ASC"
    return execute_query(query, (task_id,))

def delete_task_chat(task_id):
    """Delete all chat messages belonging to a task."""
    query = "DELETE FROM chat_messages WHERE task_id = %s"
    execute_query(query, (task_id,), commit=True)

def mark_messages_read(sender_id, receiver_id):
    """Mark a conversation as read for the given message pair."""
    query = "UPDATE chat_messages SET is_read = 1 WHERE sender_id = %s AND receiver_id = %s"
    execute_query(query, (sender_id, receiver_id), commit=True)

def get_conversations(user_id):
    """Return the distinct contacts that the user has chatted with."""
    query = """
        SELECT DISTINCT 
            CASE 
                WHEN sender_id = %s THEN receiver_id 
                ELSE sender_id 
            END as contact_id 
        FROM chat_messages 
        WHERE sender_id = %s OR receiver_id = %s
    """
    return execute_query(query, (user_id, user_id, user_id))
