# EnterpriseCore: Employee Management & Task Allocation System

A modular, production-ready full-stack web application designed for enterprise staff administration, payroll tracking, priority task allocation, and non-blocking asynchronous email notifications.

Built with **Python 3**, **Flask (Application Factory Pattern)**, **SQLite**, **Tailwind CSS (Dark Slate aesthetic)**, and **Vanilla JavaScript (ES6+)**.

---

## 🌟 Key Features

- **Role-Based Access Control (RBAC):** Distinct dashboards and security layers for `Administrator` and `Employee` roles with bcrypt hashed passwords and signed session cookies.
- **Executive Operations Dashboard:** Real-time KPI summary cards (Total Payroll, Active Staff, Completion Velocity, Backlog), staff directory with one-click inline payroll status toggling (`Paid` / `Unpaid`), and interactive task allocation tables.
- **Employee Workspace Portal:** Private compensation overview, payslip status tracking, and assigned work order cards with live status transitions (`Pending` ➔ `Ongoing` ➔ `Blocked` ➔ `Completed`).
- **Async Email Notifications (Zero Infrastructure):** Powered by Python's built-in `ThreadPoolExecutor`, `smtplib`, `ssl`, and `email.message.EmailMessage`:
  - **Task Assignment Alert:** Automatically alerts assigned employees when an administrator dispatches work.
  - **Blocker Escalation Alert:** Immediately notifies task creators/admins when an employee flags an operational impediment.
- **Tailwind Dark Slate UI/UX:** Inter font, Lucide icons, glassmorphism cards, glowing accents, live search/filtering, and a non-blocking toast alert system.
- **Automated Test Suite:** Comprehensive test coverage verifying auth, RBAC permissions, cross-tenant isolation, payroll status updates, task transitions, and fail-safe email execution.

---

## 📂 Project Architecture

```
Employee_Management_Web_Application/
├── run.py                          # Application & Gunicorn WSGI entry point (run:app)
├── render.yaml                     # Render Blueprint configuration
├── requirements.txt                # Pinned dependencies (Flask, Flask-Bcrypt, Gunicorn, python-dotenv)
├── .python-version                 # Python runtime version for Render (3.12.8)
├── .env.example                    # Environment configuration template
├── tests/
│   └── test_app.py                 # Automated unit and integration test suite
├── app/
│   ├── __init__.py                 # create_app() factory, blueprints & DB lifecycle
│   ├── config.py                   # Environment & secure cookie session settings
│   ├── database.py                 # SQLite connection manager, foreign keys & seeding
│   ├── decorators.py               # Custom RBAC decorators (@login_required, @admin_required, etc.)
│   ├── services/
│   │   ├── __init__.py
│   │   └── email_service.py        # ThreadPoolExecutor background email dispatcher
│   ├── routes/
│   │   ├── auth_routes.py          # /login, /api/auth/login, /api/auth/logout, /api/auth/me
│   │   ├── admin_routes.py         # /admin/dashboard, /api/admin/metrics, /api/admin/employees, /api/admin/tasks
│   │   └── employee_routes.py      # /employee/dashboard, /api/employee/me, /api/employee/my-tasks, /api/employee/tasks/<id>/status
│   ├── static/
│   │   ├── css/
│   │   │   └── custom.css          # Glassmorphism, animations, custom scrollbars, toast keyframes
│   │   └── js/
│   │       ├── api.js              # Unified async fetch client, toast system, formatters, logout handler
│   │       ├── admin.js            # Admin metrics, staff CRUD, 1-click payroll toggle, task dispatching
│   │       └── employee.js         # Employee portal, profile metrics, interactive task cards & blocker escalation
│   └── templates/
│       ├── base.html               # Dark slate layout with Tailwind CDN, Lucide icons, toast alert container
│       ├── auth/
│       │   └── login.html          # Glassmorphic login card with 1-click demo test credential pills
│       ├── admin/
│       │   └── dashboard.html      # Executive KPI grid, staff directory table, task allocation table, modals
│       └── employee/
│           └── dashboard.html      # Profile banner, compensation card, metrics, and live task boards
```

---

## 🚀 Quick Start Guide

### 1. Clone & Setup Environment
```bash
git clone https://github.com/MOHAMMAD-SAMEER-A/employee-management.git
cd employee-management

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
cp .env.example .env
```

### 3. Launch Development Server
```bash
python run.py
```
Open **`http://127.0.0.1:5001`** in your browser.

---

## 🔑 Pre-Seeded Demo Accounts

The local SQLite database (`instance/app.db`) automatically seeds on first launch:

| Role | Username | Password | Email |
| :--- | :--- | :--- | :--- |
| **Administrator** | `admin` | `Admin@12345` | `admin@enterprise.internal` |
| **Staff Member** | `alex.chen` | `Employee@12345` | `alex.chen@enterprise.internal` |
| **Staff Member** | `sarah.jenkins` | `Employee@12345` | `sarah.jenkins@enterprise.internal` |
| **Staff Member** | `marcus.vance` | `Employee@12345` | `marcus.vance@enterprise.internal` |

*(Convenient 1-click credential test pills are also provided directly on the `/login` screen)*

---

## 🧪 Running Tests

Execute the automated test suite:
```bash
python -m unittest discover tests
```

---

## 📧 Testing Local Email Notifications

To verify asynchronous email alerts without configuring live external SMTP credentials:
```bash
# Install aiosmtpd
pip install aiosmtpd

# Launch local SMTP sink on port 1025
python -m aiosmtpd -n -l localhost:1025
```
Emails dispatched when assigning tasks or escalating blockers will stream directly to your terminal.

---

## ☁️ Deploying to Render

This repository includes a `render.yaml` Blueprint for one-click deployment on [Render](https://render.com/).

### Option A: Deploy with Render Blueprint (`render.yaml`)
1. Push your latest commits to GitHub.
2. In the Render Dashboard, click **New +** ➔ **Blueprint**.
3. Connect this repository (`MOHAMMAD-SAMEER-A/employee-management`).
4. Render automatically detects `render.yaml`, configures Python `3.12.8`, runs `pip install -r requirements.txt`, and starts Gunicorn (`gunicorn --bind 0.0.0.0:$PORT --workers 1 --threads 4 run:app`).
5. Fill in the prompted SMTP credentials (`SMTP_USERNAME`, `SMTP_PASSWORD`) if you want live email notifications, or leave them blank.

### Option B: Manual Web Service Setup
- **Runtime:** Python 3
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn --bind 0.0.0.0:$PORT --workers 1 --threads 4 run:app`
- **Health Check Path:** `/health`
- **Recommended Environment Variables:** `SECRET_KEY`, `PYTHON_VERSION=3.12.8`, `FLASK_DEBUG=False`, `DATABASE_PATH=instance/app.db`

> **Preventing Free-Tier Sleep ("Service Waking Up"):** Render's Free tier spins down services after 15 minutes of inactivity. A scheduled GitHub Actions workflow (`.github/workflows/keep-alive.yml`) pings `/health` every 10 minutes (configurable via the `RENDER_HEALTH_URL` repository variable). Because GitHub Actions crons can occasionally be delayed, you can also use an external monitor like UptimeRobot or cron-job.org on `/health`, or upgrade to Render's **Starter** plan (\$7/month) to eliminate spin-downs completely.

> **Note on SQLite Persistence:** On Render's free tier, local disk storage is ephemeral across restarts/redeploys. For persistent SQLite storage on paid Render plans, attach a Persistent Disk (e.g., mounted at `/var/data`) and set `DATABASE_PATH=/var/data/app.db`.
