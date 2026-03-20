# bro-app

A simple Hello World desktop application built with Python and CustomTkinter.

## What is included

- `bro_app.py`: A simple CustomTkinter app with Hello World interface
- Modern dark theme UI
- Interactive button with status updates

## Prerequisites

- Python 3.7+

## Quick Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the App
```bash
python bro_app.py
```

## Features

- Modern `CustomTkinter` UI with dark theme
- Simple Hello World interface
- Interactive button that updates status
- Clean and minimal design

## Dependencies

- `customtkinter==5.2.2` - Modern UI library

## Development

- Customize appearance in `ctk.set_appearance_mode()` and `ctk.set_default_color_theme()`
- Modify button behavior in the `say_hello()` method
- Add new features by extending the `BroApp` class

The app will automatically create the database and tables on first run.

## Dependencies

- `customtkinter==5.2.2` - Modern UI library
- `mysql-connector-python==8.2.0` - MySQL driver
- `PyMySQL==1.1.0` - Alternative MySQL driver
