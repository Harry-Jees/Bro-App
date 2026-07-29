# BroApp

BroApp is a standalone Windows desktop application built with Python, CustomTkinter, and MySQL.  
It connects:
- Buddies (task requesters),
- Bros (task helpers),
- Dudes (admins).

No in-app payments are used; payment happens offline.

## Tech Stack

- Python 3.12+ (currently compatible with 3.11 as well)
- CustomTkinter
- MySQL 8.0+ (local or remote server)
- mysql-connector-python
- Pillow
- bcrypt

## Setup

1. Install Python and MySQL locally.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Create `credentials.txt` in the project root with your MySQL values:
   - `DB_HOST = "localhost"`
   - `DB_USER = "root"`
   - `DB_PASSWORD = "student"`
   - `DB_NAME = "bro_app"`
4. Create the database and tables:
   - `python -m database.setup_database --verify`
5. Start the app:
   - `python main.py`
6. Log in with your email and password; BroApp opens the saved role dashboard automatically.

## CBSE-friendly database layout

- `db_helper.py` contains the reusable MySQL CRUD helpers and transaction handling.
- `database/queries/` contains parameterized app-specific queries.
- `database/schema.sql` is the canonical schema used by `python -m database.setup_database`.
- `schema.sql` is a root-level MySQL client entry point for that canonical schema.
- Run `python -m database.seed_sample_data` to add repeat-safe demo profiles, tasks, chats, reviews, notifications, driver requests, friends, and pooling data.

## User Types

- Buddy:
  - Posts tasks
  - Marks `Task Done`
  - Can chat and leave reviews
  - Can request personal driver support from admin
- Bro:
  - Sees city-matched tasks
  - Accepts and completes tasks
  - Marks `Paid`
  - Task chat is task-scoped
- Dude (Admin):
  - Oversees users/tasks/reviews
  - Handles driver requests
  - Monitors platform activity

## Folder Structure

- `main.py`: application entry point
- `openup_loginpage.py`: login window
- `create_acc.py`: signup window
- `database/`
  - `schema.sql`
  - `db_connection.py`
  - `queries/` for data-access helpers
- `design/`
  - `components/` reusable UI components
  - `templates/` app theme and base window
- `buddy/`: buddy role screens
- `bro/`: bro role screens
- `dude/`: admin role screens
- `common_pages/`: shared screens/components
- `assets/`: map and static assets
