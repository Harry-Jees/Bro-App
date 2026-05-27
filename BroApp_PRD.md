# BroApp — Product Requirements Document (PRD)
**Version:** 1.0  
**Date:** May 2026  
**Status:** Draft

---

## 1. Product Overview

### 1.1 Product Name
**BroApp**

### 1.2 Product Summary
BroApp is a standalone desktop application that connects busy people (Buddies) with helpers (Bros) for daily errands, rides, deliveries, and home tasks. A Dude (admin) oversees and moderates the platform.

### 1.3 Problem Statement
People with busy lives need reliable helpers for everyday tasks — grocery runs, pick and drops, home chores, and short trips — but have no simple, local, organized way to find and assign them.

### 1.4 Solution
A lightweight desktop app where Buddies post tasks, Bros in the same city pick them up, and Dudes manage the overall platform — with a simple task confirmation system and a city-based map for distance and pricing.

---

## 2. User Types & Roles

### 2.1 Buddy
- The primary user of the app
- Places tasks and requests services
- Pays Bros offline (no in-app payment)
- Can search and add other Buddies/Dudes to friend list
- Clicks "Task Done" to confirm task completion

### 2.2 Bro
- Accepts and completes tasks posted by Buddies
- Sees only tasks in their own city
- Cannot access the friend search feature
- Clicks "Paid" to confirm payment received
- Chat with Buddy is deleted once task is complete

### 2.3 Dude (Admin)
- Admin of the entire platform
- Manages personal driver requests — assigns drivers on behalf of Buddies
- Moderates reviews and app activity
- Can view all tasks, users, and messages
- Does NOT drive or complete tasks themselves

---

## 3. Core Features

### 3.1 Authentication
- Login screen with role selector (Buddy / Bro / Dude)
- Create account with name, email, password, role, and city
- Secure password storage (hashed in DB)

### 3.2 Task System
- Buddy posts a task with: category, description, pickup/dropoff location, time
- Task is visible to all Bros in the same city
- Bro can accept or reject a task (Yes / No)
- Task status flow: `Open → Accepted → In Progress → Accomplished`
- Task is marked **Accomplished** only when:
  - Buddy clicks **"Task Done"** AND
  - Bro clicks **"Paid"**

### 3.3 Task Categories

| Category | Examples |
|----------|----------|
| Errand | Pick n drop, grocery run, shop delivery |
| Transport | Pooling, single day tour, multi day tour, hospital emergency |
| Lifestyle | City guide, picnics (2–6 hrs), family outings |
| Home Assist | Cleaning, cooking, mechanic, repairs |
| Custom | Any other user-defined task |

### 3.4 City & Map System
- 3 cities: City A (Northvale), City B (Easthaven), City C (Southbrook)
- Each city has 10 named places: Apartments, House, Grocery Shop, Hotel, Mall, ATM, Hospital, Colony, Park, Restaurant
- All 3 cities are surrounded by beach
- Map distances between locations are used to estimate task pricing
- Map stored as image asset in `assets/`

### 3.5 Personal Driver Request
- Buddy sends a personal driver request
- Dude receives the request via admin messages
- Dude assigns an available driver
- If accepted → driver details and T&C shown to Buddy
- If rejected → rejection message sent to Buddy

### 3.6 Chat
- Buddy ↔ Bro: task-scoped only, deleted on task completion
- Buddy ↔ Dude: persistent chat
- Buddy ↔ Buddy: persistent chat with friend list (searchable)
- Bro does NOT have friend search or persistent chat outside tasks

### 3.7 Review System
- Buddy can review a Bro after task completion
- Review includes rating and comment
- Admin (Dude) is notified of new reviews
- Bro receives a notification about their review

### 3.8 Notifications
- Bro notified when a new task is posted in their city
- Bro notified when reviewed
- Dude notified of new reviews and driver requests
- Buddy notified of task acceptance/rejection and driver assignment

### 3.9 History
- Buddy: list of all accomplished tasks
- Bro: list of all completed tasks with dates and payment status

---

## 4. Non-Functional Requirements

| Requirement | Detail |
|-------------|--------|
| Platform | Desktop only (Windows) |
| Language | Python (latest stable) |
| Database | MySQL, stored locally on device |
| UI Framework | CustomTkinter |
| Performance | Lightweight, no heavy processing |
| Storage | No cloud; all data on local machine |
| Version Control | GitHub |
| Payments | None — offline only |

---

## 5. Out of Scope (v1.0)

- Mobile app
- Cloud database
- In-app payment gateway
- GPS/live tracking
- Push notifications (system-level)
- Multi-language support

---

## 6. Success Criteria

- All 3 user types can log in and use their respective flows
- A task can be posted, accepted, completed, and archived successfully
- Chat works between Buddy and Bro and deletes on completion
- Admin (Dude) can view and manage requests
- App runs without crashes on a standard Windows desktop
