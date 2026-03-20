# bro-app

A modern desktop application built with Python, CustomTkinter, and MySQL.

## What is included

- `bro_app.py`: the CustomTkinter desktop app with modern UI
- MySQL database integration (auto-creates `bro_app_db` database)
- Modern dark/light theme support
- Scrollable notes interface with database persistence

## Prerequisites

- Python 3.11+
- MySQL Server running on localhost
- MySQL user: `root` (password: empty by default)

## Quick Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start MySQL Server
**Windows:**
- Open Services (`services.msc`)
- Find "MySQL" service
- Right-click → Start

**Or from Command Prompt (Admin):**
```cmd
net start mysql
```

### 3. Run the App
```bash
python bro_app.py
```

## Database Setup

The app will automatically:
- ✅ Connect to MySQL on `localhost`
- ✅ Create database `bro_app_db` if it doesn't exist
- ✅ Create `notes` table with proper schema
- ✅ Handle connection errors gracefully

## Features

- Modern `CustomTkinter` UI with dark theme
- MySQL database backend with automatic setup
- Add, view, and delete notes
- Responsive design with scrollable interface
- Database connection status indicator
- Retry connection functionality
- Error handling for database operations

## Troubleshooting

### App Shows "Database Disconnected"
1. **Start MySQL Server** (see setup steps above)
2. **Click "Retry Connection"** button in the app
3. **Check MySQL credentials** in the code if needed

### MySQL Connection Errors
- Ensure MySQL service is running
- Check if port 3306 is not blocked
- Verify `root` user exists with no password (default)

### Import Errors
```bash
pip install customtkinter mysql-connector-python
```

## Dependencies

- `customtkinter==5.2.2` - Modern UI library
- `mysql-connector-python==8.2.0` - MySQL driver
- `PyMySQL==1.1.0` - Alternative MySQL driver

## Database Schema

```sql
CREATE DATABASE bro_app_db;

USE bro_app_db;

CREATE TABLE notes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    details TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Development

- Modify database credentials in `MySQLDatabase.connect()`
- Customize UI colors in `ctk.set_default_color_theme()`
- Add new features by extending the `BroApp` class

The app will automatically create the database and tables on first run.

## Dependencies

- `customtkinter==5.2.2` - Modern UI library
- `mysql-connector-python==8.2.0` - MySQL driver
- `PyMySQL==1.1.0` - Alternative MySQL driver
