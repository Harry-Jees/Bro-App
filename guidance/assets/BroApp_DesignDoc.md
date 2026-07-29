# BroApp — Design Document
**Version:** 1.0  
**Date:** May 2026  
**Status:** Draft

---

## 1. Design Philosophy

- **Simple and light** — every screen should be instantly understandable
- **Role-aware** — each user type has its own colour identity
- **Consistent** — same components, same spacing, same fonts throughout
- **Flat** — no heavy gradients or shadows; clean white surfaces

---

## 2. Colour System

### 2.1 Role Colours

| User | Primary Colour | Hex | Use |
|------|---------------|-----|-----|
| Buddy | Blue | `#1A6FD4` | Buttons, headers, accents |
| Bro | Violet | `#7B4FD4` | Buttons, headers, accents |
| Dude | Gold | `#D4A017` | Buttons, headers, accents |
| All | White | `#FFFFFF` | Page background |
| All | Light Grey | `#F5F5F5` | Card backgrounds |
| All | Dark Grey | `#2C2C2C` | Body text |
| Warning/Close | Red | `#D93025` | Delete, warning, close buttons |

> All role colours should look **jovial and bright** — not corporate or muted.

### 2.2 Theme Modes

| Element | Light Mode | Dark Mode |
|---------|-----------|-----------|
| Background | `#FFFFFF` | `#1E1E1E` |
| Surface/Card | `#F5F5F5` | `#2A2A2A` |
| Body text | `#2C2C2C` | `#E0E0E0` |
| Muted text | `#777777` | `#999999` |
| Role colours (Blue/Violet/Gold) | Unchanged | Unchanged |
| Border | `#E0E0E0` | `#3A3A3A` |

> Coloured components (role-specific Blue, Violet, Gold) stay the same in both modes.

---

## 3. Typography

| Level | Size | Weight | Use |
|-------|------|--------|-----|
| Heading | 22px | Bold | Page titles |
| Subheading | 16px | Semi-bold | Section titles, card headers |
| Body | 13px | Regular | Main content, descriptions |
| Small / Muted | 11px | Regular | Timestamps, hints, labels |
| Notification / Popup | 12px | Regular | Toast messages, alerts |

**Font family:** System default sans-serif (Segoe UI on Windows)

---

## 4. Component Library

All components live in `design/components/`. Each is a reusable CustomTkinter class.

### 4.1 Buttons

| Type | Colour | Use |
|------|--------|-----|
| Primary | Role colour (Blue/Violet/Gold) | Main actions |
| Secondary | White + role colour border | Secondary actions |
| Danger | Red `#D93025` | Delete, close, cancel |
| Disabled | Grey `#AAAAAA` | Unavailable actions |

- Corner radius: 8px
- Padding: 10px vertical, 20px horizontal
- Click effect: slight darken on press

### 4.2 Input Fields
- Background: white
- Border: 1px `#CCCCCC`, focus border: role colour
- Corner radius: 6px
- Height: 36px
- Placeholder text: muted grey

### 4.3 Cards
- Background: `#F5F5F5` (light) / `#2A2A2A` (dark)
- Border: 1px `#E0E0E0`
- Corner radius: 10px
- Padding: 14px
- Used for: task cards, user cards, notification cards

### 4.4 Menu / Sidebar
- Width: 200px
- Background: role colour (light tint)
- Items: 44px height each, icon + label
- Active item: role colour background, white text
- Open/close animation: slide in from left

### 4.5 Notification / Toast
- Position: top-right corner
- Auto-dismiss: 4 seconds
- Types: Info (blue), Success (green), Warning (yellow), Error (red)
- Font: 12px, corner radius: 6px

### 4.6 Map Display
- Static image from `assets/city_map.png`
- Clickable location markers overlaid using canvas
- Selected location highlighted with role colour ring

---

## 5. Screen Layouts

### 5.1 Common Layout Structure

```
+------------------+-----------------------------+
|   Sidebar Menu   |       Main Content Area     |
|   (200px)        |       (fills remaining)     |
|                  |                             |
|  [Logo]          |  [Page Title]               |
|  [User Avatar]   |  [Content / Cards / Forms]  |
|  [Nav Items]     |                             |
|                  |                             |
+------------------+-----------------------------+
```

### 5.2 Buddy Screens

| Screen | Description |
|--------|-------------|
| Home | Welcome card, quick-post task button, recent activity |
| Post Task | Category dropdown, description field, location picker, time |
| My Tasks | List of open, in-progress, accomplished tasks |
| Task Detail | Full task info, chat button, "Task Done" button |
| Find Bro | Search Bros by name, view profile and reviews |
| Chat | Conversation list, message thread |
| Request Driver | Form to request personal driver |
| History | Accomplished tasks archive |
| Notifications | All alerts and messages |

### 5.3 Bro Screens

| Screen | Description |
|--------|-------------|
| Home | Available tasks in their city |
| Task Detail | Task info, Accept / Reject buttons |
| My Tasks | Active and completed tasks |
| Task Chat | Message thread with Buddy (task-scoped) |
| "Paid" Confirm | Button to confirm payment received |
| History | Completed tasks and payment history |
| Notifications | New task alerts, review notifications |

### 5.4 Dude (Admin) Screens

| Screen | Description |
|--------|-------------|
| Dashboard | Overview of all platform activity |
| All Tasks | Full task list with filters |
| All Users | Buddy, Bro, Dude user lists |
| Driver Requests | Incoming personal driver requests |
| Assign Driver | Assign driver to a Buddy request |
| Reviews | All reviews, moderation options |
| Admin Messages | Message Buddies or Bros directly |
| Notifications | All platform alerts |

---

## 6. Colour Theme Per Screen

Each screen applies the logged-in user's role colour to:
- Sidebar background (light tint of role colour)
- Primary buttons
- Active menu item highlight
- Page title accent underline
- Focus borders on inputs

All other elements (background, text, cards) follow the shared light/dark theme.

---

## 7. Design Rules

1. Never mix role colours on the same screen (e.g. no blue and violet together)
2. Red is reserved strictly for destructive/warning actions
3. Always use white background for main content area
4. Card borders are always subtle (1px light grey)
5. No heavy drop shadows — max 2px soft shadow if needed
6. Spacing unit: 8px grid (8, 16, 24, 32px)
7. All icons from a single consistent icon set (e.g. Feather or Material icons as PNG)
8. Theme toggle (light/dark) available in all user settings

---

## 8. Assets

All assets stored in `assets/` folder:

| Asset | File | Description |
|-------|------|-------------|
| App icon | `icon.png` | 256x256, BroApp logo |
| City map | `city_map.png` | Full map with 3 cities and 30 locations |
| Buddy avatar placeholder | `avatar_buddy.png` | Default user avatar |
| Bro avatar placeholder | `avatar_bro.png` | Default Bro avatar |
| Dude avatar placeholder | `avatar_dude.png` | Default Dude avatar |
