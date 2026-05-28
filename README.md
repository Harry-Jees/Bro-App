# BroApp

BroApp is a standalone Windows desktop application built with Python, CustomTkinter, and local MySQL.  
It connects:
- Buddies (task requesters),
- Bros (task helpers),
- Dudes (admins).

No in-app payments are used; payment happens offline.

## Tech Stack

- Python 3.12+ (currently compatible with 3.11 as well)
- CustomTkinter
- MySQL 8.0+ (local instance)
- mysql-connector-python
- Pillow
- bcrypt

## Setup

1. Install Python and MySQL locally.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Create DB config at `database/db_config.py`:
   - `DB_HOST = "localhost"`
   - `DB_USER = "root"`
   - `DB_PASSWORD = "your_password"`
   - `DB_NAME = "broapp"`
4. Run DB schema:
   - `database/schema.sql`
5. Start the app:
   - `python main.py`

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
