# TASK: Refactor Python + MySQL Desktop App for CBSE Compliance & Material UI Design

You are an expert Python developer and CBSE Computer Science (Class 12) advisor. Refactor and verify the existing Python + MySQL desktop application in this repository to meet strict academic and visual standards.

---

### Primary Objectives

1. **CBSE Class 12 CS Curriculum Alignment (Backend)**
   - Maintain all database connectivity and SQL logic strictly within CBSE Class 12 syllabus boundaries.
   - Use `mysql.connector` (or standard `pymysql`) for all database operations.
   - Separate database logic into a dedicated module named `db_helper.py`.
   - Ensure all SQL queries use parameterized placeholders (`%s`) to prevent SQL injection and comply with standard practical evaluation patterns.
   - Include explicit transaction management (`conn.commit()`) for all `INSERT`, `UPDATE`, and `DELETE` operations.
   - Use native Python data structures (`lists`, `tuples`, `dictionaries`) for data processing.

2. **Material UI Aesthetic (Frontend)**
   - Use `customtkinter` for modern Material Design styling (rounded corners, clean entry fields, card layouts, dark/light theme support, and cohesive color accents like `#6200EE`).
   - Keep UI code modular, separate from database logic, and placed in `main.py`.
   - Ensure responsive layout management using `grid` or `pack` with appropriate padding (`padx`, `pady`).

3. **Full Functionality Audit & Code Quality Recheck**
   - **Database Connection Check:** Ensure gracefully handled exceptions when the MySQL server is unreachable or credentials fail (display clear UI alert dialogs/message boxes).
   - **Complete CRUD Audit:** Verify that all Create, Read, Update, and Delete operations perform accurately without crashing.
   - **Input Validation:** Validate user input fields before submitting SQL queries (e.g., check for empty strings, correct data types for numbers).
   - **State Reset:** Clear form fields automatically upon successful database insertion or update.
   - **Code Cleanliness:** Remove redundant/dead code, add clear comments explaining the CBSE SQL logic, and include docstrings for key functions.

---

### Expected Project Architecture

Please restructure the repository into the following standard layout:

my_cbse_project/
├── main.py              # CustomTkinter Material UI main application
├── db_helper.py         # Pure CBSE-compliant MySQL database operations
├── schema.sql           # Clean SQL script to create database, tables, & seed sample data
└── requirements.txt     # Dependencies (customtkinter, mysql-connector-python)

---

### Step-by-Step Execution Instructions for the Agent

1. **Audit Existing Codebase:** Read all current files in the workspace to understand existing table structures and UI workflows.
2. **Refactor `db_helper.py`:** Standardize functions (`fetch_all()`, `add_record()`, `update_record()`, `delete_record()`) with proper try-except-finally blocks, cursor closing, and parameterized SQL statements.
3. **Refactor `main.py`:** Rebuild the UI using `customtkinter` widgets (`CTkFrame`, `CTkEntry`, `CTkButton`, `CTkLabel`, `CTkTextbox`/`CTkTreeview`). Make it look modern and sleek with Material UI spacing and colors.
4. **Recheck & Test:** Review every event handler and button callback. Ensure edge cases (like invalid numeric inputs or missing fields) are caught gracefully with user-friendly warnings.
5. **Update Documentation:** Provide a `schema.sql` file and verify `requirements.txt`.

Please begin by inspecting the existing files in the project.