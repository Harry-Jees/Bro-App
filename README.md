# Bro-App

PyQt5 multi-page demo with a welcome screen, login, and role-specific dashboards for "Bro", "Buddy", and "Dude".

## What is included

- `app.py`: Launches the stacked-window flow (welcome → login → dashboards).
- `UI/`: Shared components, styles, and layout helpers.
- `login/`: Welcome, login, and create-account pages.
- `Bro/`, `Buddy/`, `Dude/`: Simple dashboards for each role.
- `standalone_page_example.py`: Example of reusing the shared page template outside the main flow.

## Prerequisites

- Python 3.10+ (tested with Python 3.12)

## Quick Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python app.py
```

## Features

- Pure PyQt5 UI (no CustomTkinter dependency).
- Shared styling for cards, buttons, and layouts.
- Animated welcome splash, login with test users, and placeholder dashboards.

## Notes on virtual environments

A checked-in virtual environment is not required; use your preferred environment tool (e.g., `python -m venv .venv`) and keep it out of version control.
