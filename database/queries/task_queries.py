"""Task-related database helpers for BroApp."""

from db_helper import add_task, get_tasks, update_task_status
from database.db_connection import execute_query

# 5.2 Task Queries
def create_task(title, category, description, city, pickup_location,
                drop_location, urgency_level, budget, contact_num, created_by):
    """Create a new task and return the inserted task id."""
    return add_task(
        title, category, description, city, pickup_location, drop_location,
        urgency_level, budget, contact_num, created_by,
    )

def get_open_tasks_by_city(city):
    """Return open tasks for the requested city."""
    # Bros can accept work from any of the three supported locations.
    return get_tasks(status="Open")

def get_tasks_by_buddy(buddy_id):
    """Return all tasks created by the provided Buddy."""
    return get_tasks(created_by=buddy_id)

def get_tasks_by_bro(bro_id):
    """Return all tasks assigned to the provided Bro."""
    return get_tasks(assigned_to=bro_id)

def get_task_by_id(task_id):
    """Return one task by its primary key."""
    query = "SELECT * FROM tasks WHERE task_id = %s"
    results = execute_query(query, (task_id,))
    return results[0] if results else None

def accept_task(task_id, bro_id):
    """Assign a Bro to a task and mark it as assigned."""
    return update_task_status(task_id, "Assigned", assigned_to=bro_id)

def reject_task(task_id):
    """Return the task unchanged when a Bro rejects it."""
    # Rejection leaves task open for other Bros; no DB change required.
    return get_task_by_id(task_id)

def set_buddy_done(task_id):
    """Mark a task as completed by the Buddy and complete it when both sides confirm."""
    execute_query("UPDATE tasks SET buddy_done = 1 WHERE task_id = %s", (task_id,), commit=True)
    check_and_complete_task(task_id)

def set_bro_paid(task_id):
    """Mark a task as paid by the Bro and complete it when both sides confirm."""
    execute_query("UPDATE tasks SET bro_paid = 1 WHERE task_id = %s", (task_id,), commit=True)
    check_and_complete_task(task_id)

def check_and_complete_task(task_id):
    """Complete a task when both Buddy and Bro have acknowledged it."""
    task = get_task_by_id(task_id)
    if task and task['buddy_done'] == 1 and task['bro_paid'] == 1:
        update_task_status(task_id, "Completed")
        # Delete chat
        from database.queries.chat_queries import delete_task_chat
        delete_task_chat(task_id)
        # Notifications
        from database.queries.user_queries import create_notification
        create_notification(task['created_by'], 'task_accomplished', f"Task '{task['title']}' accomplished!")
        create_notification(task['assigned_to'], 'task_accomplished', f"Task '{task['title']}' accomplished!")

def get_accomplished_tasks_by_buddy(buddy_id):
    """Return completed tasks for the provided Buddy."""
    return get_tasks(created_by=buddy_id, status="Completed")

def get_accomplished_tasks_by_bro(bro_id):
    """Return completed tasks for the provided Bro."""
    return get_tasks(assigned_to=bro_id, status="Completed")

# 5.6 Driver Request Functions
def create_driver_request(buddy_id, description):
    """Create a pending driver request for a Buddy."""
    query = "INSERT INTO driver_requests (buddy_id, description) VALUES (%s, %s)"
    return execute_query(query, (buddy_id, description), commit=True)

def get_pending_driver_requests():
    """Return all pending driver requests for Dude review."""
    query = "SELECT * FROM driver_requests WHERE status = 'pending'"
    return execute_query(query)

def assign_driver(request_id, dude_id, assigned_to_name):
    """Assign a driver name to a request and notify the Buddy."""
    query = "UPDATE driver_requests SET status = 'assigned', dude_id = %s, assigned_to = %s WHERE request_id = %s"
    execute_query(query, (dude_id, assigned_to_name, request_id), commit=True)
    # Notify Buddy
    req = execute_query("SELECT buddy_id FROM driver_requests WHERE request_id = %s", (request_id,))
    if req:
        from database.queries.user_queries import create_notification
        create_notification(req[0]['buddy_id'], 'driver_assigned', f"Driver assigned: {assigned_to_name}")

def reject_driver_request(request_id, dude_id):
    """Reject a driver request and notify the Buddy."""
    query = "UPDATE driver_requests SET status = 'rejected', dude_id = %s WHERE request_id = %s"
    execute_query(query, (dude_id, request_id), commit=True)
    # Notify Buddy
    req = execute_query("SELECT buddy_id FROM driver_requests WHERE request_id = %s", (request_id,))
    if req:
        from database.queries.user_queries import create_notification
        create_notification(req[0]['buddy_id'], 'driver_rejected', "Your driver request was rejected.")

def get_driver_requests_by_buddy(buddy_id):
    """Return all driver requests created by the provided Buddy."""
    query = "SELECT * FROM driver_requests WHERE buddy_id = %s"
    return execute_query(query, (buddy_id,))
