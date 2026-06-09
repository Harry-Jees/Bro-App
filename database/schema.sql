-- BroApp MySQL Schema
-- Run this once to set up the local database

CREATE DATABASE IF NOT EXISTS bro_app;
USE bro_app;

-- 1. users
CREATE TABLE IF NOT EXISTS users (
    user_id     INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    email       VARCHAR(150) UNIQUE NOT NULL,
    password    VARCHAR(255) NOT NULL,  -- bcrypt hashed
    role        ENUM('buddy', 'bro', 'dude') NOT NULL,
    city        ENUM('city_a', 'city_b', 'city_c') NOT NULL,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 2. buddy_details
CREATE TABLE IF NOT EXISTS buddy_details (
    buddy_id    INT PRIMARY KEY,
    avatar_path VARCHAR(255),
    bio         TEXT,
    FOREIGN KEY (buddy_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- 3. bro_details
CREATE TABLE IF NOT EXISTS bro_details (
    bro_id      INT PRIMARY KEY,
    avatar_path VARCHAR(255),
    skills      TEXT,
    rating      DECIMAL(3,2) DEFAULT 0.00,
    FOREIGN KEY (bro_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- 4. dude_details
CREATE TABLE IF NOT EXISTS dude_details (
    dude_id     INT PRIMARY KEY,
    avatar_path VARCHAR(255),
    FOREIGN KEY (dude_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- 5. tasks
CREATE TABLE IF NOT EXISTS tasks (
    task_id       INT AUTO_INCREMENT PRIMARY KEY,
    title         VARCHAR(200) NOT NULL,
    category      ENUM('errand','transport','lifestyle','home_assist','custom') NOT NULL,
    description   TEXT,
    city          ENUM('city_a', 'city_b', 'city_c') NOT NULL,
    location_from VARCHAR(150),
    location_to   VARCHAR(150),
    scheduled_at  DATETIME,
    status        ENUM('open','accepted','in_progress','accomplished') DEFAULT 'open',
    buddy_done    TINYINT(1) DEFAULT 0,
    bro_paid      TINYINT(1) DEFAULT 0,
    created_by    INT NOT NULL,   -- buddy user_id
    assigned_to   INT,           -- bro user_id
    created_at    DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (created_by) REFERENCES users(user_id),
    FOREIGN KEY (assigned_to) REFERENCES users(user_id)
);

-- 6. chat_messages
CREATE TABLE IF NOT EXISTS chat_messages (
    msg_id      INT AUTO_INCREMENT PRIMARY KEY,
    task_id     INT,              -- NULL for buddy-buddy or buddy-dude chats
    sender_id   INT NOT NULL,
    receiver_id INT NOT NULL,
    message     TEXT NOT NULL,
    is_read     TINYINT(1) DEFAULT 0,
    sent_at     DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES tasks(task_id) ON DELETE CASCADE,
    FOREIGN KEY (sender_id) REFERENCES users(user_id),
    FOREIGN KEY (receiver_id) REFERENCES users(user_id)
);

-- 7. reviews
CREATE TABLE IF NOT EXISTS reviews (
    review_id   INT AUTO_INCREMENT PRIMARY KEY,
    task_id     INT NOT NULL,
    buddy_id    INT NOT NULL,
    bro_id      INT NOT NULL,
    rating      TINYINT NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comment     TEXT,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES tasks(task_id),
    FOREIGN KEY (buddy_id) REFERENCES users(user_id),
    FOREIGN KEY (bro_id) REFERENCES users(user_id)
);

-- 8. notifications
CREATE TABLE IF NOT EXISTS notifications (
    notif_id    INT AUTO_INCREMENT PRIMARY KEY,
    user_id     INT NOT NULL,
    type        VARCHAR(50),      -- 'new_task', 'task_accepted', 'review', 'driver_request', etc.
    message     TEXT NOT NULL,
    is_read     TINYINT(1) DEFAULT 0,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- 9. driver_requests
CREATE TABLE IF NOT EXISTS driver_requests (
    request_id  INT AUTO_INCREMENT PRIMARY KEY,
    buddy_id    INT NOT NULL,
    dude_id     INT,
    description TEXT,
    status      ENUM('pending','assigned','rejected') DEFAULT 'pending',
    assigned_to VARCHAR(150),     -- driver name/contact (external)
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (buddy_id) REFERENCES users(user_id),
    FOREIGN KEY (dude_id) REFERENCES users(user_id)
);

-- 10. friends
CREATE TABLE IF NOT EXISTS friends (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    user_id     INT NOT NULL,
    friend_id   INT NOT NULL,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (friend_id) REFERENCES users(user_id)
);

-- 11. pooling
CREATE TABLE IF NOT EXISTS pooling (
    pool_id INT AUTO_INCREMENT PRIMARY KEY,
    city ENUM('city_a','city_b','city_c'),
    created_by INT NOT NULL,
    route_from VARCHAR(150),
    route_to VARCHAR(150),
    scheduled_at DATETIME,
    status ENUM('open','full','completed') DEFAULT 'open',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (created_by) REFERENCES users(user_id)
);
