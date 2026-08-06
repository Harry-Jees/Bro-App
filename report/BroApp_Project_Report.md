# BroApp: On-Demand Outsourcing Services

## 1. Project Title

**BroApp – A Role-Based Task Outsourcing Desktop Application**

## 2. Abstract

BroApp is a Python desktop application that connects people who need help with people who can perform outsourced services. The application uses CustomTkinter for its graphical user interface and MySQL for permanent data storage.

The system has three roles:

- **Buddy:** creates and tracks service requests.
- **Bro:** views and accepts available tasks.
- **Dude:** manages users, tasks, reviews, notifications, and driver requests.

The application supports practical services such as grocery delivery, medical support, home cleaning, meal preparation, pet care, senior assistance, travel logistics, and custom tasks.

## 3. Objectives

1. Provide a simple desktop interface for requesting outsourced services.
2. Separate application permissions using Buddy, Bro, and Dude roles.
3. Store users, tasks, chats, reviews, and notifications in MySQL.
4. Use parameterized SQL queries for safer database operations.
5. Provide a clear, consistent CustomTkinter interface.
6. Allow users to change their current city.
7. Allow Bros to discover open tasks across all three supported cities.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application programming language |
| CustomTkinter | Desktop graphical user interface |
| MySQL | Relational database |
| `mysql.connector` | Python-to-MySQL connectivity |
| Pillow | Image and logo handling |
| bcrypt | One-way password hashing |

## 5. User Roles

### 5.1 Buddy

A Buddy is a person requesting a service. Buddies can:

- Create outsourcing tasks.
- Select a category, urgency, budget, locations, and contact number.
- View their own tasks.
- Track assigned and completed tasks.
- Chat with the assigned Bro.
- Request driver assistance.
- Submit reviews.
- Change their active location.

### 5.2 Bro

A Bro is a service provider. Bros can:

- View open tasks from all three locations.
- View category, urgency, pickup, drop, budget, and contact information.
- Accept tasks.
- Chat with Buddies about assigned tasks.
- Confirm payment.
- View completed-task history.
- Change their active location.

### 5.3 Dude

A Dude is the administrator. The Dude can:

- View dashboard statistics.
- View users and profiles.
- View all tasks and filter them.
- Manage driver requests.
- View reviews.
- View notifications.
- Change the active location.

## 6. Task Categories

The application supports these ten real-world service categories:

1. Grocery & Daily Supplies Delivery
2. Hospital & Medical Emergency Support
3. Home Cleaning & Deep Clean
4. Cooking & Meal Prep
5. Errands & Utility Runs
6. 3-Way Travel & Logistics
7. Pet Care & Walking
8. Senior Citizen Assistance
9. Event & Party Helper
10. Custom Outsource Task

Urgency levels are `Normal`, `Urgent`, and `Emergency`.

## 7. Functional Workflow

### 7.1 Login Workflow

1. The user enters an email address and password.
2. The application searches the `users` table by email.
3. bcrypt checks the entered password against the stored hash.
4. The saved role is read from the database.
5. The correct Buddy, Bro, or Dude dashboard opens.

### 7.2 Task Workflow

1. A Buddy opens **Post a New Task**.
2. The Buddy enters the title and description.
3. A practical service category is selected.
4. Pickup, drop, urgency, budget, and contact information are entered.
5. The task is inserted with status `Open`.
6. Bros can see open tasks from every supported city.
7. A Bro accepts the task and the status becomes `Assigned`.
8. After completion and payment confirmation, the status becomes `Completed`.

## 8. Repository Structure

```text
Bro-App/
├── main.py                         Application entry point
├── openup_loginpage.py             Login window
├── create_acc.py                   Account creation window
├── db_helper.py                    Shared MySQL and CRUD helpers
├── credentials.txt                 Local database configuration
├── requirements.txt                Python dependencies
├── assets/
│   ├── logo.png                    Application logo
│   └── city_map.png                Map fallback asset
├── database/
│   ├── db_config.py                Database settings loader
│   ├── db_connection.py            Compatibility query wrapper
│   ├── schema.sql                  MySQL table definitions
│   ├── setup_database.py            Database bootstrap and migration
│   ├── seed_sample_data.py          Repeat-safe sample data seeder
│   ├── task_constants.py            Categories and task statuses
│   └── queries/
│       ├── user_queries.py          User and notification queries
│       ├── task_queries.py           Task and driver queries
│       ├── chat_queries.py           Chat queries
│       └── review_queries.py         Review queries
├── Buddy/                          Buddy screens
├── Bro/                            Bro screens
├── Dude/                           Dude/admin screens
├── common_pages/                   Shared screens
└── design/
    ├── components/                 Buttons, cards, inputs, sidebar, logo
    └── templates/                  Theme and base window
```

The `guidance/` folder contains private planning and documentation material and is excluded from the submitted project report.

## 9. Database Design

The database schema is stored in `database/schema.sql`.

### 9.1 Main Tables

| Table | Purpose |
|---|---|
| `users` | Names, emails, password hashes, roles, and cities |
| `buddy_details` | Buddy-specific information |
| `bro_details` | Bro skills and ratings |
| `dude_details` | Dude/admin details |
| `tasks` | Outsourced service requests |
| `chat_messages` | Task and user communication |
| `reviews` | Ratings and comments for completed services |
| `notifications` | User alerts and activity messages |
| `driver_requests` | Requests handled by the Dude |
| `friends` | Buddy and Dude connections |
| `pooling` | Shared travel or route requests |

### 9.2 Task Table Fields

The `tasks` table includes:

- `title`
- `category`
- `description`
- `city`
- `pickup_location`
- `drop_location`
- `urgency_level`
- `budget`
- `contact_num`
- `status`
- `created_by`
- `assigned_to`
- `created_at`

Task statuses are `Open`, `Assigned`, and `Completed`.

## 10. Python and SQL Design

The application uses `mysql.connector` for all database connections. SQL values are supplied separately through `%s` placeholders.

Example:

```python
query = "SELECT * FROM users WHERE email = %s"
rows = execute_query(query, (email,))
```

Insert, update, and delete operations explicitly commit successful changes. Failed write operations roll back the transaction. Cursors and connections are closed in `finally` blocks.

The main reusable database functions include:

- `fetch_all()`
- `fetch_one()`
- `add_record()`
- `update_record()`
- `delete_record()`
- `add_task()`
- `get_tasks()`
- `update_task_status()`

## 11. User Interface Design

The interface uses CustomTkinter and a shared design system.

- Dark grey main background: `#2B2A2A`
- Lighter grey cards and panels
- Blue components: `#007ACC`
- White text in dark mode
- Shared buttons, cards, input fields, sidebar, toast notifications, and task cards
- Dark mode switch available in authenticated dashboards
- `assets/logo.png` is displayed on the login window and sidebar

## 12. Validation and Error Handling

The application validates:

- Required form fields.
- Email format.
- Password confirmation.
- Minimum password length.
- Numeric budget values.
- Valid city selections.
- Valid task categories and urgency values.

Database connection failures display a user-friendly error message instead of silently crashing the login flow.

## 13. Testing Performed

The following checks were performed:

- Full Python compilation using `compileall`.
- Import test for every Python module in the repository.
- Database connection smoke test.
- Database schema verification.
- Sample data verification.
- Task category and status validation.
- Cross-location open-task query validation.
- Logo PNG format and image-size verification.

The configured sample database contains users, tasks, chats, reviews, notifications, driver requests, friends, pooling records, and role detail records.

## 14. Limitations

- The application is designed for local desktop use.
- It does not include online payment processing.
- The three city names are currently represented by `city_a`, `city_b`, and `city_c`.
- Chat polling is basic and not implemented with real-time sockets.
- The app requires a running local MySQL server.

## 15. Future Scope

1. Add real city names and map-based location selection.
2. Add online payment integration.
3. Add profile editing for skills, biography, and avatar.
4. Add real-time chat using WebSockets.
5. Add search, filtering, and sorting for task categories.
6. Add automated unit and integration tests.
7. Package the application as a Windows executable.

## 16. Conclusion

BroApp demonstrates a complete role-based desktop application using Python, CustomTkinter, and MySQL. It applies database connectivity, parameterized SQL, user authentication, CRUD operations, form validation, reusable UI components, task management, chat, notifications, reviews, and administrator workflows.

The project is suitable as a CBSE Computer Science project because its modules clearly demonstrate Python programming, functions, lists and dictionaries, GUI programming, MySQL tables, SQL queries, and database connectivity.
