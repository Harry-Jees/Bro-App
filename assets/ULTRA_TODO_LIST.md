BROAPP — COMPLETE AI TASK TODO LIST
====================================
Stack: Python 3.12 + CustomTkinter + MySQL 8.0 (local)
Users: Buddy (blue), Bro (violet), Dude/Admin (gold)
App: Standalone desktop, white background, role-colour accents
No in-app payments. No cloud DB. Local MySQL only.

CONTEXT FOR AI:
- Buddy = posts tasks, pays offline, can chat with Buddy/Dude, clicks "Task Done"
- Bro = accepts tasks in their city, clicks "Paid", chat deleted after task done
- Dude = admin only, assigns personal drivers, moderates app
- Task complete only when BOTH buddy_done=1 AND bro_paid=1
- 3 cities: city_a, city_b, city_c. Bro sees only tasks in their city
- No friend search for Bro. Buddy and Dude can add friends.

=====================================
PHASE 1 — PROJECT SETUP
=====================================

[ ] 1.1 Create root project folder named BroApp
[ ] 1.2 Create the following subfolders inside BroApp:
        assets/
        database/
        database/queries/
        buddy/
        bro/
        dude/
        common_pages/
        design/
        design/components/
        design/templates/
[ ] 1.3 Create empty placeholder files inside each folder:
        main.py
        openup_loginpage.py
        create_acc.py
        requirements.txt
        .gitignore
        database/db_connection.py
        database/db_config.py
        database/schema.sql
        database/queries/task_queries.py
        database/queries/user_queries.py
        database/queries/chat_queries.py
        database/queries/review_queries.py
        design/templates/theme.py
        design/templates/base_window.py
        design/components/button.py
        design/components/card.py
        design/components/sidebar.py
        design/components/input_field.py
        design/components/toast.py
        design/components/avatar.py
[ ] 1.4 Write requirements.txt with:
        customtkinter
        mysql-connector-python
        Pillow
        bcrypt
[ ] 1.5 Write .gitignore with:
        __pycache__/
        *.pyc
        db_config.py
        .env
[ ] 1.6 Initialise git repo, make first commit "Initial project structure"

=====================================
PHASE 2 — DATABASE SETUP
=====================================

[x] 2.1 Write schema.sql — CREATE DATABASE broapp IF NOT EXISTS
[x] 2.2 Write schema.sql — CREATE TABLE users:
        user_id INT AUTO_INCREMENT PRIMARY KEY
        name VARCHAR(100) NOT NULL
        email VARCHAR(150) UNIQUE NOT NULL
        password VARCHAR(255) NOT NULL (bcrypt hashed)
        role ENUM('buddy','bro','dude') NOT NULL
        city ENUM('city_a','city_b','city_c') NOT NULL
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
[x] 2.3 Write schema.sql — CREATE TABLE buddy_details:
        buddy_id INT PRIMARY KEY (FK → users.user_id)
        avatar_path VARCHAR(255)
        bio TEXT
[x] 2.4 Write schema.sql — CREATE TABLE bro_details:
        bro_id INT PRIMARY KEY (FK → users.user_id)
        avatar_path VARCHAR(255)
        skills TEXT
        rating DECIMAL(3,2) DEFAULT 0.00
[x] 2.5 Write schema.sql — CREATE TABLE dude_details:
        dude_id INT PRIMARY KEY (FK → users.user_id)
        avatar_path VARCHAR(255)
[x] 2.6 Write schema.sql — CREATE TABLE tasks:
        task_id INT AUTO_INCREMENT PRIMARY KEY
        title VARCHAR(200) NOT NULL
        category ENUM('errand','transport','lifestyle','home_assist','custom')
        description TEXT
        city ENUM('city_a','city_b','city_c') NOT NULL
        location_from VARCHAR(150)
        location_to VARCHAR(150)
        scheduled_at DATETIME
        status ENUM('open','accepted','in_progress','accomplished') DEFAULT 'open'
        buddy_done TINYINT(1) DEFAULT 0
        bro_paid TINYINT(1) DEFAULT 0
        created_by INT NOT NULL (FK → users.user_id — must be buddy)
        assigned_to INT (FK → users.user_id — must be bro, nullable)
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
[x] 2.7 Write schema.sql — CREATE TABLE chat_messages:
        msg_id INT AUTO_INCREMENT PRIMARY KEY
        task_id INT (FK → tasks.task_id, nullable — null for buddy-buddy or buddy-dude)
        sender_id INT NOT NULL (FK → users.user_id)
        receiver_id INT NOT NULL (FK → users.user_id)
        message TEXT NOT NULL
        is_read TINYINT(1) DEFAULT 0
        sent_at DATETIME DEFAULT CURRENT_TIMESTAMP
[x] 2.8 Write schema.sql — CREATE TABLE reviews:
        review_id INT AUTO_INCREMENT PRIMARY KEY
        task_id INT NOT NULL (FK → tasks.task_id)
        buddy_id INT NOT NULL (FK → users.user_id)
        bro_id INT NOT NULL (FK → users.user_id)
        rating TINYINT NOT NULL (CHECK 1-5)
        comment TEXT
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
[x] 2.9 Write schema.sql — CREATE TABLE notifications:
        notif_id INT AUTO_INCREMENT PRIMARY KEY
        user_id INT NOT NULL (FK → users.user_id)
        type VARCHAR(50) — values: new_task, task_accepted, task_rejected,
             task_accomplished, new_review, driver_request, driver_assigned,
             driver_rejected, new_message
        message TEXT NOT NULL
        is_read TINYINT(1) DEFAULT 0
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
[x] 2.10 Write schema.sql — CREATE TABLE driver_requests:
        request_id INT AUTO_INCREMENT PRIMARY KEY
        buddy_id INT NOT NULL (FK → users.user_id)
        dude_id INT (FK → users.user_id, nullable until assigned)
        description TEXT
        status ENUM('pending','assigned','rejected') DEFAULT 'pending'
        assigned_to VARCHAR(150) — external driver name/contact
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
[x] 2.11 Write schema.sql — CREATE TABLE friends:
        id INT AUTO_INCREMENT PRIMARY KEY
        user_id INT NOT NULL (FK → users.user_id)
        friend_id INT NOT NULL (FK → users.user_id)
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        NOTE: Only Buddy and Dude can have entries here. Bro cannot.
[x] 2.12 Write schema.sql — CREATE TABLE pooling:
        pool_id INT AUTO_INCREMENT PRIMARY KEY
        city ENUM('city_a','city_b','city_c')
        created_by INT NOT NULL (FK → users.user_id)
        route_from VARCHAR(150)
        route_to VARCHAR(150)
        scheduled_at DATETIME
        status ENUM('open','full','completed') DEFAULT 'open'
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
[ ] 2.13 Run schema.sql on local MySQL to create all tables
[ ] 2.14 Verify all tables created correctly with SHOW TABLES and DESCRIBE each
[x] 2.15 Write database/db_config.py:
        DB_HOST = "localhost"
        DB_USER = "root"
        DB_PASSWORD = "your_password"
        DB_NAME = "broapp"
[x] 2.16 Write database/db_connection.py:
        Import db_config
        Function get_connection() returns mysql.connector.connect using config
        Function close_connection(conn, cursor) safely closes both
        Wrap in try/except, print error if connection fails
[ ] 2.17 Test db_connection.py — run a test SELECT 1 to confirm it works

=====================================
PHASE 3 — DESIGN SYSTEM
=====================================

[x] 3.1 Write design/templates/theme.py with ALL constants:
        ROLE_COLOURS = {"buddy": "#1A6FD4", "bro": "#7B4FD4", "dude": "#D4A017"}
        BG_LIGHT = "#FFFFFF"
        BG_DARK = "#1E1E1E"
        SURFACE_LIGHT = "#F5F5F5"
        SURFACE_DARK = "#2A2A2A"
        TEXT_LIGHT = "#2C2C2C"
        TEXT_DARK = "#E0E0E0"
        TEXT_MUTED = "#777777"
        BORDER_LIGHT = "#E0E0E0"
        DANGER = "#D93025"
        SUCCESS = "#2E7D32"
        FONT_HEADING = ("Segoe UI", 22, "bold")
        FONT_SUBHEAD = ("Segoe UI", 16, "bold")
        FONT_BODY = ("Segoe UI", 13)
        FONT_SMALL = ("Segoe UI", 11)
        FONT_NOTIF = ("Segoe UI", 12)
        RADIUS = 8
        PADDING = 14
        SPACING = 8

[x] 3.2 Write design/components/button.py:
        Class BroButton(ctk.CTkButton)
        Accepts: text, role, type (primary/secondary/danger/disabled), command
        Primary: bg = role colour, text = white
        Secondary: bg = white, border = role colour, text = role colour
        Danger: bg = #D93025, text = white
        Disabled: bg = #AAAAAA
        Corner radius: 8, padding: 10x20
        Hover: slightly darker shade of bg colour

[x] 3.3 Write design/components/input_field.py:
        Class BroInput(ctk.CTkEntry)
        Accepts: placeholder, role (for focus colour)
        Default border: #CCCCCC
        Focus border: role colour
        Height: 36, corner radius: 6
        Background: white

[x] 3.4 Write design/components/card.py:
        Class BroCard(ctk.CTkFrame)
        Accepts: parent, title, subtitle, body_text, role, on_click
        Background: SURFACE_LIGHT
        Border: 1px BORDER_LIGHT
        Corner radius: 10
        Padding: 14px all sides
        Clickable: bind click event if on_click provided
        Show role colour left border accent (4px)

[x] 3.5 Write design/components/sidebar.py:
        Class Sidebar(ctk.CTkFrame)
        Accepts: parent, role, user, nav_items list, on_navigate callback
        Width: 200px fixed
        Background: light tint of role colour (10% opacity)
        Top: app logo text "BroApp" + user name + role badge
        Nav items: 44px height each, icon placeholder + label text
        Active item: role colour bg, white text
        Bottom: logout button (danger style)
        Slide animation on open/close if possible

[x] 3.6 Write design/components/toast.py:
        Class Toast
        Function show_toast(parent, message, type, duration=4000)
        Types: info (blue), success (green), warning (yellow), error (red)
        Position: top-right corner of window
        Auto-dismiss after duration ms
        Smooth fade out if possible

[x] 3.7 Write design/components/avatar.py:
        Class Avatar(ctk.CTkLabel)
        Accepts: parent, image_path, size, role
        Circular crop using Pillow
        Fallback: initials in coloured circle if no image
        Border ring: role colour

[x] 3.8 Write design/templates/base_window.py:
        Class BaseWindow(ctk.CTk)
        Accepts: user dict, role string
        Sets window title "BroApp"
        Sets geometry 1000x650
        Sets appearance mode light
        Creates sidebar on left (200px)
        Creates content frame on right (fills remaining)
        Method switch_frame(new_frame_class) to navigate between screens
        Stores current_user and current_role as instance variables
        Method toggle_theme() switches light/dark

=====================================
PHASE 4 — AUTHENTICATION SCREENS
=====================================

[x] 4.1 Write openup_loginpage.py:
        Window size: 500x400, centred on screen
        App title "BroApp" at top in large bold text
        Email input field
        Password input field (masked)
        Role selector: CTkSegmentedButton with Buddy / Bro / Dude
        Login button (role colour changes based on selection)
        "Create Account" link text at bottom
        On login click:
          - Validate fields not empty
          - Query: SELECT * FROM users WHERE email=? AND role=?
          - Verify bcrypt password
          - If valid: load role home screen, pass user dict
          - If invalid: show error toast "Invalid email or password"
        On "Create Account" click: open create_acc.py

[x] 4.2 Write create_acc.py:
        Window size: 500x520, centred on screen
        Fields: Full Name, Email, Password, Confirm Password
        Role selector: Buddy / Bro / Dude (segmented button)
        City selector: City A / City B / City C (dropdown)
        Register button
        "Back to Login" link
        On register click:
          - Validate all fields filled
          - Validate email format
          - Validate password == confirm password
          - Validate password length min 6
          - Check email not already in users table
          - Hash password with bcrypt
          - INSERT into users
          - INSERT into role-specific details table (buddy_details / bro_details / dude_details)
          - Show success toast
          - Redirect to login screen

=====================================
PHASE 5 — DATABASE QUERY FUNCTIONS
=====================================

[x] 5.1 Write database/queries/user_queries.py:
        get_user_by_email(email, role) → returns user dict or None
        get_user_by_id(user_id) → returns user dict
        get_all_users_by_role(role) → returns list
        get_all_users_by_city(city) → returns list
        get_bro_details(bro_id) → returns bro_details dict
        get_buddy_details(buddy_id) → returns buddy_details dict
        update_bro_rating(bro_id) → recalculates avg from reviews table
        search_users(query, role) → search by name/email, filter by role

[x] 5.2 Write database/queries/task_queries.py:
        create_task(title, category, description, city, loc_from, loc_to,
                    scheduled_at, created_by) → returns task_id
        get_open_tasks_by_city(city) → returns list of open tasks
        get_tasks_by_buddy(buddy_id) → returns all tasks for a buddy
        get_tasks_by_bro(bro_id) → returns all accepted tasks for a bro
        get_task_by_id(task_id) → returns full task dict
        accept_task(task_id, bro_id) → UPDATE status=accepted, assigned_to=bro_id
        reject_task(task_id) → task stays open, no change (bro just ignores)
        set_buddy_done(task_id) → UPDATE buddy_done=1, check completion
        set_bro_paid(task_id) → UPDATE bro_paid=1, check completion
        check_and_complete_task(task_id):
          SELECT buddy_done, bro_paid WHERE task_id=?
          If both=1: UPDATE status=accomplished
                     Call delete_task_chat(task_id)
                     INSERT notification for buddy and bro
        get_accomplished_tasks_by_buddy(buddy_id)
        get_accomplished_tasks_by_bro(bro_id)

[x] 5.3 Write database/queries/chat_queries.py:
        send_message(sender_id, receiver_id, message, task_id=None)
        get_messages(user1_id, user2_id) → all messages between two users
        get_task_chat(task_id) → all messages for a task
        delete_task_chat(task_id) → DELETE FROM chat_messages WHERE task_id=?
        mark_messages_read(sender_id, receiver_id)
        get_conversations(user_id) → list of distinct people user has chatted with

[x] 5.4 Write database/queries/review_queries.py:
        create_review(task_id, buddy_id, bro_id, rating, comment)
        get_reviews_for_bro(bro_id) → list of reviews
        get_review_by_task(task_id) → single review or None
        check_review_exists(task_id) → bool

[x] 5.5 Write notification helper functions in database/queries/user_queries.py:
        create_notification(user_id, type, message)
        get_notifications(user_id) → list, newest first
        mark_notification_read(notif_id)
        mark_all_notifications_read(user_id)
        get_unread_count(user_id) → int

[x] 5.6 Write driver request functions in database/queries/task_queries.py:
        create_driver_request(buddy_id, description) → request_id
        get_pending_driver_requests() → list for dude
        assign_driver(request_id, dude_id, assigned_to_name)
        reject_driver_request(request_id, dude_id)
        get_driver_requests_by_buddy(buddy_id)

[x] 5.7 Write friends functions in database/queries/user_queries.py:
        add_friend(user_id, friend_id)
        remove_friend(user_id, friend_id)
        get_friends(user_id) → list of user dicts
        is_friend(user_id, friend_id) → bool
        NOTE: Only allow if role is buddy or dude — add role check

=====================================
PHASE 6 — BUDDY MODULE
=====================================

[x] 6.1 Write buddy/buddy_home.py:
        Extends BaseWindow
        Sidebar nav items: Home, Post Task, My Tasks, Find Bro,
                           Request Driver, Chat, History, Notifications
        Home content: Welcome card with buddy name
        Quick stats: open tasks count, in-progress count
        "Post a Task" button prominent at top
        Recent tasks list (last 5) as BroCard components

[x] 6.2 Write buddy/post_task.py:
        Form with fields:
          Task Title (input)
          Category (dropdown: Errand / Transport / Lifestyle / Home Assist / Custom)
          Description (multiline text box)
          Location From (dropdown of 10 city locations)
          Location To (dropdown of 10 city locations)
          Scheduled Date and Time (date picker or manual input)
        Submit button: calls create_task() with buddy's city
        On success: show toast "Task posted!", go back to home
        On fail: show error toast with reason

[x] 6.3 Write buddy/my_tasks.py:
        Tab view: Open | Accepted | In Progress | Accomplished
        Each tab shows task cards using BroCard
        Card shows: title, category, status, scheduled time, assigned Bro name
        Click card: opens task_detail.py for that task

[x] 6.4 Write buddy/task_detail.py:
        Shows full task info
        If status = in_progress: show "Task Done" button
        "Task Done" button: calls set_buddy_done(task_id)
                            then check_and_complete_task(task_id)
                            shows toast "Waiting for Bro to confirm payment"
        If both confirmed: show "Task Accomplished!" message
        Chat button: opens buddy_chat.py scoped to this task
        Shows assigned Bro name and rating if assigned

[x] 6.5 Write buddy/buddy_chat.py:
        Two modes:
        Mode 1 — Task chat (task_id provided):
          Shows messages from get_task_chat(task_id)
          Send message box at bottom
          Refresh/poll every 5 seconds for new messages
          Chat header shows Bro name and task title
        Mode 2 — Friend chat (no task_id):
          Left panel: friends list from get_friends(buddy_id)
          Search bar at top of friends list
          Right panel: message thread with selected friend
          Send message, refresh every 5 seconds

[x] 6.6 Write buddy/find_bro.py:
        Search bar to search Bros by name
        Calls search_users(query, role='bro')
        Results as BroCard: name, rating, skills
        Click card: shows Bro profile popup
        Profile popup: name, rating, reviews list, "Add to Friends" button
        NOTE: This is for reviewing Bros, not direct task assignment

[x] 6.7 Write buddy/request_driver.py:
        Description text area "Describe your driver need"
        Submit button: calls create_driver_request(buddy_id, description)
        After submit: show "Request sent to admin" toast
        Below: list of buddy's past driver requests with status badges
               (pending = yellow, assigned = green, rejected = red)
        If assigned: show driver name/contact details

[x] 6.8 Write buddy/buddy_history.py:
        List of accomplished tasks from get_accomplished_tasks_by_buddy()
        Each item shows: task title, category, Bro name, date completed
        Clickable: shows full task detail (read-only)
        "Leave Review" button if no review exists for that task yet

[x] 6.9 Write buddy/buddy_notifications.py:
        List of all notifications from get_notifications(buddy_id)
        Grouped: Today / Earlier
        Unread notifications highlighted
        Click: mark as read
        "Mark all read" button at top
        Types shown with icons or colour dots:
          task_accepted = green
          task_rejected = red
          task_accomplished = blue
          driver_assigned = gold
          driver_rejected = red
          new_message = grey

[x] 6.10 Write review screen (can be inside buddy_history.py as popup):
        Star rating selector (1-5)
        Comment text area
        Submit button: calls create_review(task_id, buddy_id, bro_id, rating, comment)
        After submit: update Bro rating (call update_bro_rating)
                      create notification for Bro and Dude
                      show success toast

=====================================
PHASE 7 — BRO MODULE
=====================================

[x] 7.1 Write bro/bro_home.py:
        Extends BaseWindow
        Sidebar nav items: Home, Available Tasks, My Tasks, Chat, History, Notifications
        Home content: Welcome card with Bro name
        Prominent section: "Tasks Available in Your City" count
        Quick list of latest 3 open tasks as cards
        Each card has: title, category, location, time, "View" button

[x] 7.2 Write bro/task_list.py:
        Full list of open tasks in Bro's city
        Calls get_open_tasks_by_city(bro_city)
        Filter bar: by category (dropdown)
        Each task as BroCard: title, description preview, locations, scheduled time
        Click card: opens bro_task_detail.py

[x] 7.3 Write bro/bro_task_detail.py:
        Shows full task info: title, category, description, locations, time, buddy name
        Two buttons: Accept (green/violet) | Reject (red)
        Accept: calls accept_task(task_id, bro_id)
                UPDATE status = accepted
                create notification for Buddy (task_accepted)
                show toast "Task accepted!"
                redirect to my_tasks
        Reject: closes detail, task stays open for other Bros
        If task already accepted by another Bro: show "Unavailable" message

[x] 7.4 Write bro/my_tasks.py (Bro version):
        Tab view: Active | Accomplished
        Active: tasks assigned to this Bro with status != accomplished
        Each card shows: task title, buddy name, location, scheduled time
        Click: opens bro_task_detail (in progress view)
        In-progress view shows:
          Full task info
          Chat button (opens task chat with Buddy)
          "Paid" button: calls set_bro_paid(task_id)
                         then check_and_complete_task(task_id)
                         shows toast "Payment confirmed!"

[x] 7.5 Write bro/bro_chat.py:
        Task-scoped only — Bro can only chat about active tasks
        Left panel: list of active tasks (as chat threads)
        Right panel: message thread for selected task
        Shows Buddy name in header
        Send message, refresh every 5 seconds
        NOTE: No friend search, no persistent chat outside tasks

[x] 7.6 Write bro/bro_history.py:
        List of accomplished tasks from get_accomplished_tasks_by_bro()
        Shows: task title, buddy name, date completed, payment status
        Read-only detail view on click

[x] 7.7 Write bro/bro_notifications.py:
        Same structure as buddy notifications
        Types: new_task (in city), task_accomplished, new_review
        Unread badge count shown on sidebar nav item

=====================================
PHASE 8 — DUDE (ADMIN) MODULE
=====================================

[x] 8.1 Write dude/dude_dashboard.py:
        Extends BaseWindow (gold theme)
        Sidebar nav: Dashboard, All Tasks, All Users, Driver Requests,
                     Reviews, Messages, Notifications
        Dashboard cards showing counts:
          Total Users | Total Tasks | Open Tasks | Pending Driver Requests
          Total Reviews | Accomplished Tasks
        Recent activity feed (last 10 notifications across all users)

[x] 8.2 Write dude/all_tasks.py:
        Table/list of ALL tasks across all cities
        Columns: task_id, title, category, city, status, buddy name, bro name, created_at
        Filter by: city, status, category
        Click row: shows full task detail (read-only for admin)

[x] 8.3 Write dude/all_users.py:
        Tab view: Buddies | Bros | Dudes
        Each tab: list of users with name, email, city, created_at
        Click: shows user profile detail popup
        Bro profile shows: rating, skills, completed task count

[x] 8.4 Write dude/driver_requests.py:
        List of all driver requests
        Filter: pending / assigned / rejected
        Each request card shows: buddy name, description, date, status
        Click pending request: shows assign_driver popup

[x] 8.5 Write dude/assign_driver.py (popup or sub-screen):
        Shows request details
        Input field: Driver Name / Contact
        Assign button: calls assign_driver(request_id, dude_id, driver_name)
                       create notification for Buddy (driver_assigned)
                       show success toast
        Reject button: calls reject_driver_request(request_id, dude_id)
                       create notification for Buddy (driver_rejected)
                       show toast

[x] 8.6 Write dude/reviews_panel.py:
        List of all reviews
        Columns: Buddy name, Bro name, rating (stars), comment, date
        Filter by Bro name or rating
        Read-only — Dude can view but not edit reviews
        Unread/new reviews highlighted

[x] 8.7 Write dude/dude_notifications.py:
        Same structure as other notification screens
        Types: new_review, driver_request, new_message
        Mark read, mark all read

=====================================
PHASE 9 — COMMON PAGES
=====================================

[ ] 9.1 Write common_pages/map_view.py:
        Loads assets/city_map.png using Pillow
        Displays in CTkLabel or Canvas
        Overlays clickable markers for each of the 30 locations
        City A locations (10): Hospital, Mall, Park, Apartments, Grocery Shop,
                                House, ATM, Hotel, Restaurant, Colony
        City B locations (10): same types, different positions on map
        City C locations (10): same types, different positions on map
        On marker click: returns location name (used in post_task dropdowns)
        Selected marker: highlights with role colour ring

[ ] 9.2 Write common_pages/notifications_base.py:
        Base class for notification screens
        Reused by buddy, bro, dude notification screens
        Handles: fetch, display, mark read logic

[ ] 9.3 Write common_pages/history_base.py:
        Base class for history screens
        Handles: fetch list, display cards, click-to-detail logic

=====================================
PHASE 10 — MAIN ENTRY POINT
=====================================

[ ] 10.1 Write main.py:
        Import customtkinter
        Set default appearance mode to light
        Set default colour theme to blue
        Launch openup_loginpage.py window
        mainloop()

[ ] 10.2 Ensure navigation flow works end to end:
        main.py → login → (buddy home OR bro home OR dude dashboard)
        Each home screen navigates between its own module screens
        Logout from any screen returns to login

=====================================
PHASE 11 — INTEGRATION & LOGIC CHECKS
=====================================

[ ] 11.1 Test full Buddy flow:
        Register as Buddy → Login → Post task → See task in list → Chat →
        Click Task Done → Confirm it sets buddy_done=1

[ ] 11.2 Test full Bro flow:
        Register as Bro (same city) → Login → See task in list →
        Accept task → Chat with Buddy → Click Paid → Confirm bro_paid=1

[ ] 11.3 Test task completion logic:
        After both buddy_done=1 and bro_paid=1:
        Confirm status = accomplished in DB
        Confirm chat messages deleted for that task_id
        Confirm notifications created for both users

[ ] 11.4 Test Dude driver request flow:
        Buddy submits driver request →
        Dude logs in, sees request →
        Assigns driver → Buddy notified with driver name

[ ] 11.5 Test review flow:
        Buddy submits review for Bro after task accomplished →
        Confirm review in DB →
        Confirm Bro rating updated →
        Confirm Dude notification created

[ ] 11.6 Test chat deletion:
        Complete a task, then query chat_messages WHERE task_id = completed task
        Result should be 0 rows

[ ] 11.7 Test Bro city filter:
        Post task in city_a → Login as Bro in city_b →
        Confirm task NOT visible to city_b Bro

[ ] 11.8 Test friend search:
        Buddy searches for another Buddy by name →
        Adds as friend → Confirm friends table has entry
        Login as Bro → Confirm no friend search option available

[ ] 11.9 Test notification creation:
        Each event type creates correct notification for correct user(s)
        Unread count updates correctly on sidebar

[ ] 11.10 Test dark/light theme toggle:
        Switch theme on any screen →
        Confirm background, text, cards change
        Confirm role colours (blue/violet/gold) stay unchanged

=====================================
PHASE 12 — FINAL CHECKS
=====================================

[ ] 12.1 Check all screens use BroButton, BroInput, BroCard components
         (no raw ctk widgets used directly in screen files)

[ ] 12.2 Check all DB queries use parameterised queries (no string formatting)
         to prevent SQL injection

[ ] 12.3 Check all passwords are bcrypt hashed — no plain text in DB

[ ] 12.4 Check db_config.py is in .gitignore and NOT committed

[ ] 12.5 Check no hardcoded role colours or fonts in screen files —
         all must import from theme.py

[ ] 12.6 Check all screens have error handling for DB connection failure

[ ] 12.7 Check no file is over 200 lines — split if needed

[ ] 12.8 Check city map image exists at assets/city_map.png

[ ] 12.9 Final GitHub commit: "BroApp v1.0 — complete"

[ ] 12.10 Write README.md with:
         Project name and description
         Setup instructions (MySQL, pip install, run schema.sql, python main.py)
         User type descriptions
         Folder structure overview

=====================================
END OF TODO LIST
=====================================