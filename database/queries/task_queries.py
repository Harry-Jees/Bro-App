from database.db_connection import execute_query

# 5.2 Task Queries
def create_task(title, category, description, city, loc_from, loc_to, scheduled_at, created_by):
    query = """
        INSERT INTO tasks (title, category, description, city, location_from, location_to, scheduled_at, created_by)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """
    params = (title, category, description, city, loc_from, loc_to, scheduled_at, created_by)
    return execute_query(query, params, commit=True)

def get_open_tasks_by_city(city):
    query = "SELECT * FROM tasks WHERE city = %s AND status = 'open'"
    return execute_query(query, (city,))

def get_tasks_by_buddy(buddy_id):
    query = "SELECT * FROM tasks WHERE created_by = %s"
    return execute_query(query, (buddy_id,))

def get_tasks_by_bro(bro_id):
    query = "SELECT * FROM tasks WHERE assigned_to = %s"
    return execute_query(query, (bro_id,))

def get_task_by_id(task_id):
    query = "SELECT * FROM tasks WHERE task_id = %s"
    results = execute_query(query, (task_id,))
    return results[0] if results else None

def accept_task(task_id, bro_id):
    query = "UPDATE tasks SET status = 'accepted', assigned_to = %s WHERE task_id = %s AND status = 'open'"
    return execute_query(query, (bro_id, task_id), commit=True)

def reject_task(task_id):
    # Rejection leaves task open for other Bros; no DB change required.
    return get_task_by_id(task_id)

def set_buddy_done(task_id):
    execute_query("UPDATE tasks SET buddy_done = 1 WHERE task_id = %s", (task_id,), commit=True)
    check_and_complete_task(task_id)

def set_bro_paid(task_id):
    execute_query("UPDATE tasks SET bro_paid = 1 WHERE task_id = %s", (task_id,), commit=True)
    check_and_complete_task(task_id)

def check_and_complete_task(task_id):
    task = get_task_by_id(task_id)
    if task and task['buddy_done'] == 1 and task['bro_paid'] == 1:
        execute_query("UPDATE tasks SET status = 'accomplished' WHERE task_id = %s", (task_id,), commit=True)
        # Delete chat
        from database.queries.chat_queries import delete_task_chat
        delete_task_chat(task_id)
        # Notifications
        from database.queries.user_queries import create_notification
        create_notification(task['created_by'], 'task_accomplished', f"Task '{task['title']}' accomplished!")
        create_notification(task['assigned_to'], 'task_accomplished', f"Task '{task['title']}' accomplished!")

def get_accomplished_tasks_by_buddy(buddy_id):
    query = "SELECT * FROM tasks WHERE created_by = %s AND status = 'accomplished'"
    return execute_query(query, (buddy_id,))

def get_accomplished_tasks_by_bro(bro_id):
    query = "SELECT * FROM tasks WHERE assigned_to = %s AND status = 'accomplished'"
    return execute_query(query, (bro_id,))

# 5.6 Driver Request Functions
def create_driver_request(buddy_id, description):
    query = "INSERT INTO driver_requests (buddy_id, description) VALUES (%s, %s)"
    return execute_query(query, (buddy_id, description), commit=True)

def get_pending_driver_requests():
    query = "SELECT * FROM driver_requests WHERE status = 'pending'"
    return execute_query(query)

def assign_driver(request_id, dude_id, assigned_to_name):
    query = "UPDATE driver_requests SET status = 'assigned', dude_id = %s, assigned_to = %s WHERE request_id = %s"
    execute_query(query, (dude_id, assigned_to_name, request_id), commit=True)
    # Notify Buddy
    req = execute_query("SELECT buddy_id FROM driver_requests WHERE request_id = %s", (request_id,))
    if req:
        from database.queries.user_queries import create_notification
        create_notification(req[0]['buddy_id'], 'driver_assigned', f"Driver assigned: {assigned_to_name}")

def reject_driver_request(request_id, dude_id):
    query = "UPDATE driver_requests SET status = 'rejected', dude_id = %s WHERE request_id = %s"
    execute_query(query, (dude_id, request_id), commit=True)
    # Notify Buddy
    req = execute_query("SELECT buddy_id FROM driver_requests WHERE request_id = %s", (request_id,))
    if req:
        from database.queries.user_queries import create_notification
        create_notification(req[0]['buddy_id'], 'driver_rejected', "Your driver request was rejected.")

def get_driver_requests_by_buddy(buddy_id):
    query = "SELECT * FROM driver_requests WHERE buddy_id = %s"
    return execute_query(query, (buddy_id,))
