# CampusCare — Campus Complaint & Maintenance Management System

A local Flask + SQLite application built for the Software Project Management assignment.

## Features

- Student registration and login
- Student complaint submission and status tracking
- Admin complaint list, search, status filtering and status updates
- Admin dashboard summary
- Two SQLite tables: `users` and `complaints`
- Two roles: `student` and `admin`
- Local operation; no external APIs or cloud services

## Requirements

- Python 3.10 or newer
- Visual Studio Code
- Python extension for VS Code

## Run in VS Code (Windows)

1. Extract the ZIP file.
2. Open VS Code.
3. Select **File → Open Folder** and choose the `campus_complaint_system` folder.
4. Open **Terminal → New Terminal**.
5. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

6. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in that terminal:
   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
   Then activate again. Alternatively use Command Prompt:
   `.venv\Scripts\activate.bat`

7. Install Flask:

   ```powershell
   py -m pip install -r requirements.txt
   ```

8. Start the application:

   ```powershell
   py app.py
   ```

9. Open the local address printed in the terminal, normally:
   `http://127.0.0.1:5000`

## Demo administrator login

- Email: `admin@campus.local`
- Password: `Admin@123`

Students can create their own accounts using **Create an account** on the login page.

## First demonstration workflow

1. Sign in as admin and inspect the empty dashboard.
2. Sign out.
3. Register a student account and sign in.
4. Submit a complaint (for example: Internet not working, Lab 2).
5. Sign out and sign in as admin.
6. Search for the complaint and change its status to **In Progress**.
7. Add an admin note and save.
8. Sign out and sign back in as the student to verify the updated status.
9. As admin, change it to **Resolved** and show the summary counters.

## Database

The SQLite database file `campus_complaints.db` is created automatically in the project folder the first time the application starts. It contains two tables:

- `users`
- `complaints`

To reset demo data, stop the server, delete `campus_complaints.db`, and run `py app.py` again. This recreates the database and demo administrator.

## Suggested test cases

| ID | Test | Expected result |
|---|---|---|
| TC-01 | Register a student with valid details | Account is created |
| TC-02 | Submit a complaint with all valid fields | Complaint appears with Pending status |
| TC-03 | Submit a complaint with missing required fields | Validation message appears; no record is created |
| TC-04 | Admin changes status to Resolved | Student sees Resolved status after signing in |

## Important notes

- The seeded administrator password is for classroom demonstration only. Change it before any real deployment.
- `debug=True` is intended only for local development. Do not expose this development server to a public network.
- This project is a teaching prototype, not a production university service.
- The assignment requires you to maintain your own progress record, screenshots, actual test evidence and project report. Record what you genuinely implement and test.
