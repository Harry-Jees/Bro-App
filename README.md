# bro-app

A modern desktop application built with Python, CustomTkinter, and MySQL.

## What is included

- `bro_app.py`: the CustomTkinter desktop app with modern UI
- MySQL database integration (auto-creates `bro_app_db` database)
- Modern dark/light theme support
- Scrollable notes interface

## Features

- Modern `CustomTkinter` UI with dark theme
- MySQL database backend
- Add, view, and delete notes
- Responsive design with scrollable interface
- Professional styling and animations

## Prerequisites

- Python 3.11+
- MySQL Server running on localhost
- MySQL user: `root` (password: empty by default)

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure MySQL Server is running on localhost

3. Update database credentials in `bro_app.py` if needed:
   ```python
   self.connection = mysql.connector.connect(
       host="localhost",
       user="your_username",
       password="your_password",
       database="bro_app_db"
   )
   ```

## Run

```bash
python bro_app.py
```

The app will automatically create the database and tables on first run.

## Dependencies

- `customtkinter==5.2.2` - Modern UI library
- `mysql-connector-python==8.2.0` - MySQL driver
- `PyMySQL==1.1.0` - Alternative MySQL driver
