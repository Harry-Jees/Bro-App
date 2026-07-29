# BroApp Project Report

## 1. Overview
BroApp is a desktop-based task outsourcing application built in Python with CustomTkinter for the user interface and MySQL for persistent storage. The application connects three user roles:

- Buddy: user who posts tasks and requests help
- Bro: helper who accepts and completes tasks
- Dude: admin who manages requests, reviews, and platform activity

The system is designed as a lightweight local Windows desktop app for handling day-to-day task assistance without requiring cloud infrastructure or in-app payments.

## 2. Repository Analysis
The repository is organized around a modular desktop application structure:

- main.py: application entry point
- openup_loginpage.py: login flow
- create_acc.py: sign-up flow
- Bro/: Bro-role screens and task handling views
- Buddy/: Buddy-role screens such as task posting and task tracking
- Dude/: admin dashboard and request management UI
- database/: schema, connection handling, and query modules
- design/: reusable UI components and themed templates
- common_pages/: shared pages such as notifications and history views

This structure suggests a role-based MVC-style separation, where each user role has its own screen modules and the shared database layer handles persistence.

## 3. Core Functional Areas

### 3.1 Authentication and User Management
The app supports a login and account creation workflow for different user roles. User identity is stored in a MySQL database and role-based navigation is used to direct users to their respective dashboards.

### 3.2 Task Management
Buddies can create tasks, while Bros can browse and accept tasks in their city. The app also supports task lifecycle states such as open, accepted, in progress, and accomplished.

### 3.3 Chat and Communication
The app includes task-related chat flows between users. The codebase also contains messaging and notification support for task progress and review events.

### 3.4 Reviews and Notifications
The repository includes review handling and notification generation for events such as task acceptance, task completion, and driver assignment.

### 3.5 Driver Requests
The Dude/admin role includes support for driver requests initiated by Buddies, which can be assigned or rejected through the admin interface.

## 4. Technical Architecture

### 4.1 Frontend
The UI is implemented using CustomTkinter, which provides a modern desktop-style interface. The design layer is separated into reusable components such as:

- button
- input field
- card
- sidebar
- toast

Theme and base-window behavior are also abstracted into reusable templates for a consistent experience.

### 4.2 Backend and Database
MySQL is used as the database backend. The database layer is separated into:

- database/db_config.py for configuration
- database/db_connection.py for connection handling
- database/queries/ for role-specific query helpers
- database/schema.sql for the schema definition

The repository also includes a bootstrap script in database/setup_database.py to create the database and tables.

### 4.3 Security and Data Handling
The app stores passwords using bcrypt hashing, and the database query helpers are structured around parameterized SQL operations to reduce injection risks.

## 5. Strengths of the Project
- Clear role-based architecture for Buddy, Bro, and Dude users
- Modular code organization with separate folders for each role
- Reusable UI component system
- Database setup and schema management are reasonably well organized
- Good foundation for a desktop task-sharing platform

## 6. Current Gaps and Improvement Areas
Although the project is functional in structure, a few areas could be improved:

- The task model is still relatively limited and could be expanded for more diverse task categories
- The UI could be further standardized across all screens for a more polished experience
- The task posting workflow can be made more robust with better validation and state resets
- Some navigation and screen transitions could be more consistent across views

## 7. Recommended Next Steps
1. Expand task categories to support more diverse outsourcing requests.
2. Refine the task posting and task management workflow.
3. Standardize the visual theme across all screens.
4. Add stronger validation and error handling for forms and database operations.
5. Improve navigation so the active tab always reflects the current screen.

## 8. Conclusion
BroApp is a well-structured desktop application prototype for a local task outsourcing platform. Its role-based design, MySQL-backed data layer, and CustomTkinter UI provide a strong base for further development into a more complete and polished product.
