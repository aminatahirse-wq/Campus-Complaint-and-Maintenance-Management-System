# 🏫 CampusCare – Campus Complaint and Maintenance Management System

<p align="center">

**A Smart and Centralized Campus Complaint Management Solution**

</p>

---

## 📌 Project Overview

CampusCare is a web-based Campus Complaint and Maintenance Management System designed to improve communication between students and university administration. The system provides a centralized platform where students can submit complaints regarding campus facilities, track complaint progress, and receive updates.

Administrators can efficiently manage student complaints, monitor submitted issues, update complaint statuses, and ensure timely resolution of maintenance problems.

The main objective of CampusCare is to create a better, more organized, and responsive university environment through digital complaint management.

---

## 🎯 Project Objectives

- Provide students with an easy-to-use complaint submission platform.
- Improve communication between students and administrators.
- Maintain organized records of campus complaints.
- Allow students to track complaint progress.
- Help administrators manage and resolve complaints efficiently.
- Reduce manual paperwork and improve maintenance management.

---

## ✨ Key Features

### 👨‍🎓 Student Module
- Student Registration and Login.
- Secure User Authentication.
- Submit New Campus Complaints.
- View Submitted Complaints.
- Track Complaint Status.
- Access Personal Student Dashboard.

### 👨‍💼 Administrator Module
- Administrator Login.
- Admin Dashboard.
- View and Manage Student Complaints.
- Update Complaint Status.
- Monitor Pending Complaints.
- Manage Complaint Resolution Progress.

### 🔐 Security Features
- User Authentication.
- Password-Based Login.
- CSRF Protection.
- Role-Based Access for Students and Administrators.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Flask | Web Application Framework |
| HTML5 | Web Page Structure |
| CSS3 | Styling and Responsive Interface |
| SQLite | Database Management |
| Jinja2 | Dynamic HTML Templates |
| JavaScript | Frontend Interactions |
| Git & GitHub | Version Control and Project Hosting |
| Visual Studio Code | Development Environment |

---

## 📂 Project Structure

```text
CampusCare/
│
├── campus_complaint_system/
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── images/
│   │   └── js/
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── admin_dashboard.html
│   │   ├── student_dashboard.html
│   │   ├── new_complaint.html
│   │   └── error.html
│   │
│   ├── app.py
│   ├── campus_complaints.db
│   ├── requirements.txt
│   └── README.md
│
└── .gitignore
```

---

## ⚙️ Installation and Setup

Follow these steps to run CampusCare on your local computer.

### 1. Clone the Repository

```bash
git clone https://github.com/aminatahirse-wq/Campus-Complaint-and-Maintenance-Management-System.git
```

### 2. Open the Project Folder

```bash
cd Campus-Complaint-and-Maintenance-Management-System
cd campus_complaint_system
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

---

## 🔑 Demo Administrator Account

For testing purposes, the application provides a demo administrator account.

| Field | Credentials |
|---|---|
| Email | admin@campus.local |
| Password | Admin@123 |

**Note:** These are demonstration credentials. Change the default password before deploying the application in a real environment.

---

## 🗄️ Database

CampusCare uses SQLite for storing and managing application data.

The database supports the management of:
- Student Accounts
- Administrator Accounts
- Campus Complaints
- Complaint Status and Progress

---

## 🚀 Future Enhancements

- Email Notifications for Complaint Updates.
- Complaint Priority Management.
- Image Attachments for Complaints.
- Advanced Search and Filtering.
- Complaint Analytics and Reports.
- Mobile-Friendly Interface.
- Feedback and Rating System.

---

## 🎓 Project Purpose

This project is developed as an academic software development project to demonstrate practical implementation of web technologies, database management, authentication, and complaint management functionality.

---

## 👩‍💻 Developer

**Amina Tahir**

GitHub: [aminatahirse-wq](https://github.com/aminatahirse-wq)

---

## 📄 License

This project is developed for educational and academic purposes.

---

<p align="center">

**CampusCare – Your Campus, Cared For. 💙**

*Making University Complaint Management Smarter and Easier.*

</p>
