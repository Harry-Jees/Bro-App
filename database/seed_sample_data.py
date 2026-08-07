"""Seed a complete, repeat-safe demo dataset for BroApp.

Run with: ``python -m database.seed_sample_data``
"""

import mysql.connector

from database.db_config import get_connection_settings


def _find_user(cursor, email):
    cursor.execute("SELECT user_id, role, city FROM users WHERE email = %s", (email,))
    return cursor.fetchone()


def _find_task(cursor, title):
    cursor.execute("SELECT task_id FROM tasks WHERE title = %s", (title,))
    row = cursor.fetchone()
    return row["task_id"] if row else None


def _insert_task(cursor, task, buddy_id, bro_id=None):
    task_id = _find_task(cursor, task["title"])
    if task_id:
        return task_id
    cursor.execute(
        """INSERT INTO tasks
           (title, category, description, city, pickup_location, drop_location,
            urgency_level, budget, contact_num, status, buddy_done, bro_paid,
            created_by, assigned_to)
           VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
        (
            task["title"], task["category"], task["description"], task["city"],
            task["pickup"], task["drop"], task["urgency"], task["budget"],
            task["contact"], task["status"], task["buddy_done"], task["bro_paid"],
            buddy_id, bro_id,
        ),
    )
    return cursor.lastrowid


def seed_sample_data():
    """Insert linked records only when each demo record is missing."""
    connection = mysql.connector.connect(**get_connection_settings())
    cursor = connection.cursor(dictionary=True)
    try:
        emails = {
            "dude": "arjun.mehta@broapp.local",
            "buddy_a": "aisha.khan@broapp.local",
            "buddy_b": "kabir.singh@broapp.local",
            "buddy_c": "meera.iyer@broapp.local",
            "bro_a": "rohan.sharma@broapp.local",
            "bro_b": "vikram.patel@broapp.local",
            "bro_c": "neha.verma@broapp.local",
            "bro_d": "aditya.rao@broapp.local",
            "bro_e": "zoya.kapoor@broapp.local",
        }
        users = {key: _find_user(cursor, email) for key, email in emails.items()}
        missing = [key for key, user in users.items() if user is None]
        if missing:
            raise RuntimeError("Missing seeded users: " + ", ".join(missing))

        connection.commit()
        connection.start_transaction()
        dude_id = users["dude"]["user_id"]
        buddy_a = users["buddy_a"]["user_id"]
        buddy_b = users["buddy_b"]["user_id"]
        buddy_c = users["buddy_c"]["user_id"]
        bro_a = users["bro_a"]["user_id"]
        bro_b = users["bro_b"]["user_id"]
        bro_c = users["bro_c"]["user_id"]
        bro_d = users["bro_d"]["user_id"]
        bro_e = users["bro_e"]["user_id"]

        cursor.executemany(
            "INSERT IGNORE INTO buddy_details (buddy_id, bio) VALUES (%s, %s)",
            [(buddy_a, "Organised household tasks and errands."),
             (buddy_b, "Needs reliable home and travel support."),
             (buddy_c, "Often requests city logistics and meal help.")],
        )
        cursor.executemany(
            "INSERT IGNORE INTO bro_details (bro_id, skills, rating) VALUES (%s, %s, %s)",
            [(bro_a, "Delivery, grocery runs, pet care", 4.80),
             (bro_b, "Cleaning, cooking, senior assistance", 4.60),
             (bro_c, "Medical support and utility errands", 4.90),
             (bro_d, "Travel logistics and event setup", 4.70),
             (bro_e, "Home services and meal preparation", 4.50)],
        )
        cursor.execute(
            "INSERT IGNORE INTO dude_details (dude_id, avatar_path) VALUES (%s, %s)",
            (dude_id, "assets/avatars/arjun.png"),
        )

        tasks = [
            {"title": "Sample grocery delivery", "category": "Grocery & Daily Supplies Delivery", "description": "Buy weekly groceries and deliver them home.", "city": "Metroville", "pickup": "City Market", "drop": "Aisha Khan Residence", "urgency": "Normal", "budget": 800, "contact": "9000000001", "status": "Open", "buddy_done": 0, "bro_paid": 0, "buddy": buddy_a, "bro": None},
            {"title": "Sample medicine support", "category": "Hospital & Medical Emergency Support", "description": "Collect prescription medicine from the hospital pharmacy.", "city": "Metroville", "pickup": "City Hospital Pharmacy", "drop": "Aisha Khan Residence", "urgency": "Emergency", "budget": 500, "contact": "9000000001", "status": "Assigned", "buddy_done": 0, "bro_paid": 0, "buddy": buddy_a, "bro": bro_c},
            {"title": "Sample home deep clean", "category": "Home Cleaning & Deep Clean", "description": "Deep clean the kitchen and two bathrooms.", "city": "Greenwood", "pickup": "Kabir Singh Residence", "drop": None, "urgency": "Normal", "budget": 1800, "contact": "9000000002", "status": "Assigned", "buddy_done": 0, "bro_paid": 0, "buddy": buddy_b, "bro": bro_b},
            {"title": "Sample meal preparation", "category": "Cooking & Meal Prep", "description": "Prepare a healthy family dinner for six people.", "city": "Gateway City", "pickup": "Meera Iyer Residence", "drop": None, "urgency": "Normal", "budget": 2000, "contact": "9000000003", "status": "Open", "buddy_done": 0, "bro_paid": 0, "buddy": buddy_c, "bro": None},
            {"title": "Sample utility run", "category": "Errands & Utility Runs", "description": "Pay the electricity bill and drop a parcel.", "city": "Metroville", "pickup": "Aisha Khan Residence", "drop": "Main Post Office", "urgency": "Urgent", "budget": 650, "contact": "9000000001", "status": "Completed", "buddy_done": 1, "bro_paid": 1, "buddy": buddy_a, "bro": bro_a},
            {"title": "Sample three-way transport", "category": "3-Way Travel & Logistics", "description": "Complete a residence, airport, and return-home route.", "city": "Gateway City", "pickup": "Meera Iyer Residence", "drop": "City Airport", "urgency": "Urgent", "budget": 2400, "contact": "9000000003", "status": "Assigned", "buddy_done": 0, "bro_paid": 0, "buddy": buddy_c, "bro": bro_d},
            {"title": "Sample pet care visit", "category": "Pet Care & Walking", "description": "Walk the dog and take it to the vet.", "city": "Metroville", "pickup": "Aisha Khan Residence", "drop": "City Vet Clinic", "urgency": "Urgent", "budget": 900, "contact": "9000000001", "status": "Open", "buddy_done": 0, "bro_paid": 0, "buddy": buddy_a, "bro": None},
            {"title": "Sample senior companion", "category": "Senior Citizen Assistance", "description": "Accompany a senior citizen to a clinic appointment.", "city": "Greenwood", "pickup": "Kabir Singh Residence", "drop": "Community Clinic", "urgency": "Normal", "budget": 1200, "contact": "9000000002", "status": "Assigned", "buddy_done": 0, "bro_paid": 0, "buddy": buddy_b, "bro": bro_b},
            {"title": "Sample event helper", "category": "Event & Party Helper", "description": "Help set up tables and clean after a birthday event.", "city": "Gateway City", "pickup": "Community Hall", "drop": None, "urgency": "Normal", "budget": 1600, "contact": "9000000003", "status": "Open", "buddy_done": 0, "bro_paid": 0, "buddy": buddy_c, "bro": None},
            {"title": "Sample custom support", "category": "Custom Outsource Task", "description": "Collect a repaired appliance and test it at home.", "city": "Metroville", "pickup": "Repair Centre", "drop": "Aisha Khan Residence", "urgency": "Normal", "budget": 700, "contact": "9000000001", "status": "Completed", "buddy_done": 1, "bro_paid": 1, "buddy": buddy_a, "bro": bro_e},
        ]
        task_ids = {task["title"]: _insert_task(cursor, task, task["buddy"], task["bro"]) for task in tasks}

        assigned_task = task_ids["Sample medicine support"]
        completed_task = task_ids["Sample utility run"]
        custom_completed = task_ids["Sample custom support"]
        cursor.executemany(
            "INSERT INTO chat_messages (task_id, sender_id, receiver_id, message) VALUES (%s, %s, %s, %s)",
            [
                (assigned_task, buddy_a, bro_c, "Please call me when you reach the pharmacy."),
                (assigned_task, bro_c, buddy_a, "I am on the way and will update you shortly."),
                (custom_completed, buddy_a, bro_e, "Thanks for testing the appliance before delivery."),
            ],
        ) if _chat_seed_missing(cursor, assigned_task) else None

        _add_notification(cursor, buddy_a, "task_accepted", "Your medicine support task has been assigned.")
        _add_notification(cursor, buddy_b, "new_task", "Your deep-clean request is visible to nearby Bros.")
        _add_notification(cursor, bro_c, "task_accepted", "You have been assigned the medicine support task.")
        _add_notification(cursor, dude_id, "platform_update", "Sample activity has been added to the platform.")

        _add_driver_request(cursor, buddy_c, dude_id)
        _add_friend(cursor, buddy_a, buddy_b)
        _add_friend(cursor, buddy_b, buddy_c)
        _add_pool(cursor, buddy_a, "Aisha Khan Residence", "City Market")

        for task_id in (completed_task, custom_completed):
            cursor.execute(
                "SELECT review_id FROM reviews WHERE task_id = %s AND buddy_id = %s AND bro_id = %s",
                (task_id, buddy_a, bro_a if task_id == completed_task else bro_e),
            )
            if not cursor.fetchone():
                cursor.execute(
                    "INSERT INTO reviews (task_id, buddy_id, bro_id, rating, comment) VALUES (%s, %s, %s, %s, %s)",
                    (task_id, buddy_a, bro_a if task_id == completed_task else bro_e, 5, "Reliable and professional service."),
                )

        connection.commit()
        return {
            "tasks": len(tasks),
            "chat_messages": 3,
            "notifications": 4,
            "driver_requests": 1,
            "friends": 2,
            "pooling": 1,
            "reviews": 2,
        }
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()


def _chat_seed_missing(cursor, task_id):
    cursor.execute("SELECT COUNT(*) AS count FROM chat_messages WHERE task_id = %s", (task_id,))
    return cursor.fetchone()["count"] == 0


def _add_notification(cursor, user_id, notification_type, message):
    cursor.execute(
        "SELECT notif_id FROM notifications WHERE user_id = %s AND message = %s",
        (user_id, message),
    )
    if not cursor.fetchone():
        cursor.execute(
            "INSERT INTO notifications (user_id, type, message) VALUES (%s, %s, %s)",
            (user_id, notification_type, message),
        )


def _add_driver_request(cursor, buddy_id, dude_id):
    description = "Need a driver for a multi-stop family appointment."
    cursor.execute(
        "SELECT request_id FROM driver_requests WHERE buddy_id = %s AND description = %s",
        (buddy_id, description),
    )
    if not cursor.fetchone():
        cursor.execute(
            "INSERT INTO driver_requests (buddy_id, dude_id, description) VALUES (%s, %s, %s)",
            (buddy_id, dude_id, description),
        )


def _add_friend(cursor, user_id, friend_id):
    cursor.execute(
        "SELECT id FROM friends WHERE user_id = %s AND friend_id = %s",
        (user_id, friend_id),
    )
    if not cursor.fetchone():
        cursor.execute(
            "INSERT INTO friends (user_id, friend_id) VALUES (%s, %s)",
            (user_id, friend_id),
        )


def _add_pool(cursor, created_by, route_from, route_to):
    cursor.execute(
        "SELECT pool_id FROM pooling WHERE created_by = %s AND route_from = %s AND route_to = %s",
        (created_by, route_from, route_to),
    )
    if not cursor.fetchone():
        cursor.execute(
            "INSERT INTO pooling (city, created_by, route_from, route_to, scheduled_at) VALUES (%s, %s, %s, %s, %s)",
            ("Metroville", created_by, route_from, route_to, "2026-08-01 09:00:00"),
        )


if __name__ == "__main__":
    result = seed_sample_data()
    print("Sample data is ready:", result)
