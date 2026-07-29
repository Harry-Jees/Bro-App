# BroApp — Implementation Document
**Version:** 1.0  
**Date:** May 2026  
**Status:** Draft

---

## 1. Tech Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| Language | Python | 3.12+ |
| UI Framework | CustomTkinter | Latest |
| Database | MySQL | 8.0+ (local) |
| DB Connector | mysql-connector-python | Latest |
| Image Handling | Pillow (PIL) | Latest |
| Version Control | Git + GitHub | — |
| IDE | VS Code | Latest |

---

## 2. Project Folder Structure

```
BroApp/
│
├── main.py                    # Entry point — launches login screen
├── openup_loginpage.py        # Login screen
├── create_acc.py              # Create account screen
├── requirements.txt           # All pip dependencies
├── .gitignore                 # Excludes db_config, __pycache__, etc.
│
├── assets/
│   ├── icon.png               # App icon
│   ├── city_map.png           # City map image
│   ├── avatar_buddy.png
│   ├── avatar_bro.png
│   └── avatar_dude.png
│
├── database/
│   ├── db_connection.py       # MySQL connection handler
│   ├── schema.sql             # Full DB schema (run once to set up)
│   └── queries/
│       ├── task_queries.py
│       ├── user_queries.py
│       ├── chat_queries.py
│       └── review_queries.py
│
├── buddy/
│   ├── buddy_home.py
│   ├── post_task.py
│   ├── my_tasks.py
│   ├── task_detail.py
│   ├── buddy_chat.py
│   ├── request_driver.py
│   ├── find_bro.py
│   ├── buddy_history.py
│   └── buddy_notifications.py
│
├── bro/
│   ├── bro_home.py
│   ├── task_list.py
│   ├── bro_task_detail.py
│   ├── bro_chat.py
│   ├── bro_history.py
│   └── bro_notifications.py
│
├── dude/
│   ├── dude_dashboard.py
│   ├── all_tasks.py
│   ├── all_users.py
│   ├── driver_requests.py
│   ├── assign_driver.py
│   ├── reviews_panel.py
│   └── dude_notifications.py
│
├── common_pages/
│   ├── map_view.py            # City map display with clickable markers
│   ├── chat_base.py           # Base chat component
│   ├── history_base.py
│   └── notifications_base.py
│
└── design/
    ├── components/
    │   ├── button.py          # Custom button component
    │   ├── card.py            # Task/user card component
    │   ├── sidebar.py         # Sidebar menu component
    │   ├── input_field.py     # Styled input field
    │   ├── toast.py           # Notification toast
    │   └── avatar.py          # User avatar circle
    └── templates/
        ├── base_window.py     # Base window with sidebar
        └── theme.py           # Colour and font constants
```

---

## 3. Database Schema

### 3.1 users
```sql
CREATE TABLE users (
    user_id     INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    email       VARCHAR(150) UNIQUE NOT NULL,
    password    VARCHAR(255) NOT NULL,  -- bcrypt hashed
    role        ENUM('buddy', 'bro', 'dude') NOT NULL,
    city        ENUM('city_a', 'city_b', 'city_c') NOT NULL,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### 3.2 buddy_details
```sql
CREATE TABLE buddy_details (
    buddy_id    INT PRIMARY KEY,
    avatar_path VARCHAR(255),
    bio         TEXT,
    FOREIGN KEY (buddy_id) REFERENCES users(user_id)
);
```

### 3.3 bro_details
```sql
CREATE TABLE bro_details (
    bro_id      INT PRIMARY KEY,
    avatar_path VARCHAR(255),
    skills      TEXT,
    rating      DECIMAL(3,2) DEFAULT 0.00,
    FOREIGN KEY (bro_id) REFERENCES users(user_id)
);
```

### 3.4 dude_details
```sql
CREATE TABLE dude_details (
    dude_id     INT PRIMARY KEY,
    avatar_path VARCHAR(255),
    FOREIGN KEY (dude_id) REFERENCES users(user_id)
);
```

### 3.5 tasks
```sql
CREATE TABLE tasks (
    task_id       INT AUTO_INCREMENT PRIMARY KEY,
    title         VARCHAR(200) NOT NULL,
    category      ENUM('errand','transport','lifestyle','home_assist','custom') NOT NULL,
    description   TEXT,
    city          ENUM('city_a', 'city_b', 'city_c') NOT NULL,
    location_from VARCHAR(150),
    location_to   VARCHAR(150),
    scheduled_at  DATETIME,
    status        ENUM('open','accepted','in_progress','accomplished') DEFAULT 'open',
    buddy_done    TINYINT(1) DEFAULT 0,
    bro_paid      TINYINT(1) DEFAULT 0,
    created_by    INT NOT NULL,   -- buddy user_id
    assigned_to   INT,           -- bro user_id
    created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (created_by) REFERENCES users(user_id),
    FOREIGN KEY (assigned_to) REFERENCES users(user_id)
);
```

### 3.6 chat_messages
```sql
CREATE TABLE chat_messages (
    msg_id      INT AUTO_INCREMENT PRIMARY KEY,
    task_id     INT,              -- NULL for buddy-buddy or buddy-dude chats
    sender_id   INT NOT NULL,
    receiver_id INT NOT NULL,
    message     TEXT NOT NULL,
    is_read     TINYINT(1) DEFAULT 0,
    sent_at     DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES tasks(task_id),
    FOREIGN KEY (sender_id) REFERENCES users(user_id),
    FOREIGN KEY (receiver_id) REFERENCES users(user_id)
);
```

### 3.7 reviews
```sql
CREATE TABLE reviews (
    review_id   INT AUTO_INCREMENT PRIMARY KEY,
    task_id     INT NOT NULL,
    buddy_id    INT NOT NULL,
    bro_id      INT NOT NULL,
    rating      TINYINT NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comment     TEXT,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES tasks(task_id),
    FOREIGN KEY (buddy_id) REFERENCES users(user_id),
    FOREIGN KEY (bro_id) REFERENCES users(user_id)
);
```

### 3.8 notifications
```sql
CREATE TABLE notifications (
    notif_id    INT AUTO_INCREMENT PRIMARY KEY,
    user_id     INT NOT NULL,
    type        VARCHAR(50),      -- 'new_task', 'task_accepted', 'review', 'driver_request', etc.
    message     TEXT NOT NULL,
    is_read     TINYINT(1) DEFAULT 0,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
```

### 3.9 driver_requests
```sql
CREATE TABLE driver_requests (
    request_id  INT AUTO_INCREMENT PRIMARY KEY,
    buddy_id    INT NOT NULL,
    dude_id     INT,
    description TEXT,
    status      ENUM('pending','assigned','rejected') DEFAULT 'pending',
    assigned_to VARCHAR(150),     -- driver name/contact (external)
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (buddy_id) REFERENCES users(user_id),
    FOREIGN KEY (dude_id) REFERENCES users(user_id)
);
```

### 3.10 friends
```sql
CREATE TABLE friends (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    user_id     INT NOT NULL,
    friend_id   INT NOT NULL,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (friend_id) REFERENCES users(user_id)
);
```

---

## 4. Key Implementation Logic

### 4.1 DB Connection (database/db_connection.py)
```python
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="broapp"
    )
```

> Store credentials in a separate `db_config.py` and add it to `.gitignore`.

### 4.2 Task Completion Logic
```python
def check_task_completion(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT buddy_done, bro_paid FROM tasks WHERE task_id = %s",
        (task_id,)
    )
    row = cursor.fetchone()
    if row[0] == 1 and row[1] == 1:
        cursor.execute(
            "UPDATE tasks SET status='accomplished' WHERE task_id = %s",
            (task_id,)
        )
        delete_task_chat(task_id)  # delete chat after task done
        conn.commit()
    cursor.close()
    conn.close()

def delete_task_chat(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM chat_messages WHERE task_id = %s",
        (task_id,)
    )
    conn.commit()
    cursor.close()
    conn.close()
```

### 4.3 Theme Constants (design/templates/theme.py)
```python
ROLE_COLOURS = {
    "buddy": "#1A6FD4",
    "bro":   "#7B4FD4",
    "dude":  "#D4A017"
}

BG_LIGHT   = "#FFFFFF"
BG_DARK    = "#1E1E1E"
CARD_LIGHT = "#F5F5F5"
CARD_DARK  = "#2A2A2A"
TEXT_LIGHT = "#2C2C2C"
TEXT_DARK  = "#E0E0E0"
DANGER     = "#D93025"

FONT_HEADING  = ("Segoe UI", 22, "bold")
FONT_SUBHEAD  = ("Segoe UI", 16, "bold")
FONT_BODY     = ("Segoe UI", 13)
FONT_SMALL    = ("Segoe UI", 11)
```

### 4.4 Base Window (design/templates/base_window.py)
```python
import customtkinter as ctk
from design.components.sidebar import Sidebar
from design.templates.theme import *

class BaseWindow(ctk.CTk):
    def __init__(self, user, role):
        super().__init__()
        self.user = user
        self.role = role
        self.title("BroApp")
        self.geometry("1000x650")
        ctk.set_appearance_mode("light")

        self.sidebar = Sidebar(self, role=role, user=user)
        self.sidebar.pack(side="left", fill="y")

        self.content = ctk.CTkFrame(self, fg_color=BG_LIGHT)
        self.content.pack(side="right", fill="both", expand=True)
```

---

## 5. Key Logic Flows

### 5.1 Login Flow
```
User opens app
→ Login screen shown
→ User enters email + password + selects role
→ DB query: SELECT * FROM users WHERE email=? AND role=?
→ Password verified (bcrypt)
→ If valid: load role-specific home screen
→ If invalid: show error toast
```

### 5.2 Post Task Flow
```
Buddy clicks "Post Task"
→ Fills form (category, description, location, time)
→ INSERT into tasks (status='open', city=buddy's city)
→ INSERT notification for all Bros in same city
→ Task appears in Bro's task list
```

### 5.3 Task Completion Flow
```
Buddy clicks "Task Done"  → UPDATE tasks SET buddy_done=1
Bro clicks "Paid"         → UPDATE tasks SET bro_paid=1
Both = 1?                 → UPDATE tasks SET status='accomplished'
                          → DELETE chat_messages WHERE task_id=?
                          → INSERT into notifications (task accomplished)
```

### 5.4 Personal Driver Request Flow
```
Buddy submits driver request
→ INSERT into driver_requests (status='pending')
→ Dude receives notification
→ Dude reviews and assigns driver
→ UPDATE driver_requests SET status='assigned', assigned_to='Driver Name'
→ Buddy notified with driver details
```

---

## 6. Python Libraries (requirements.txt)

```
customtkinter
mysql-connector-python
Pillow
bcrypt
```

Install with:
```bash
pip install -r requirements.txt
```

---

## 7. GitHub Workflow

```bash
# Initial setup (Day 1)
git init
git remote add origin https://github.com/yourname/broapp.git
git add .
git commit -m "Initial project structure"
git push -u origin main

# Daily commits
git add .
git commit -m "Day 1 — DB schema and login screen complete"
git push
```

### .gitignore
```
__pycache__/
*.pyc
db_config.py
*.db
.env
```

---

## 8. Implementation Warnings

- Do NOT store plain text passwords — always use `bcrypt`
- Do NOT hardcode DB credentials — use `db_config.py` (gitignored)
- Do NOT make code heavy — keep each file under 200 lines where possible
- Do NOT use any language other than Python and MySQL
- DB is local only — no cloud, no remote connections
- Keep all reusable UI components in `design/components/`
- Commit to GitHub at the end of every day

---

## 9. Setup Instructions (for new machine)

1. Install Python 3.12+
2. Install MySQL 8.0 and start the server
3. Run `schema.sql` to create the `broapp` database and all tables
4. Clone the GitHub repo
5. Run `pip install -r requirements.txt`
6. Create `database/db_config.py` with your MySQL credentials
7. Run `python main.py` to launch the app
