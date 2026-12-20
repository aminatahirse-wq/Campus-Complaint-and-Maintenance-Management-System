import os
import sqlite3
import secrets
from functools import wraps
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, flash, abort
from werkzeug.security import generate_password_hash, check_password_hash

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = os.path.join(BASE_DIR, "campus_complaints.db")

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-development-secret-key")


def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL CHECK(role IN ('student', 'admin')),
                created_at TEXT NOT NULL
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                category TEXT NOT NULL,
                location TEXT NOT NULL,
                description TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending'
                    CHECK(status IN ('Pending', 'In Progress', 'Resolved', 'Rejected')),
                admin_note TEXT DEFAULT '',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                FOREIGN KEY(student_id) REFERENCES users(id)
            )
        """)
        admin = db.execute("SELECT id FROM users WHERE email = ?", ("admin@campus.local",)).fetchone()
        if not admin:
            db.execute(
                "INSERT INTO users(full_name,email,password_hash,role,created_at) VALUES(?,?,?,?,?)",
                ("System Administrator", "admin@campus.local",
                 generate_password_hash("Admin@123"), "admin",
                 datetime.now().strftime("%Y-%m-%d %H:%M"))
            )


def login_required(role=None):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if not session.get("user_id"):
                flash("Please sign in to continue.", "warning")
                return redirect(url_for("login"))
            if role and session.get("role") != role:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


@app.before_request
def csrf_token():
    if "_csrf" not in session:
        session["_csrf"] = secrets.token_hex(16)
    if request.method == "POST":
        submitted = request.form.get("_csrf", "")
        if not secrets.compare_digest(submitted, session.get("_csrf", "")):
            abort(400, description="Invalid or missing form security token. Refresh and try again.")


@app.context_processor
def inject_globals():
    return {"csrf_token_value": session.get("_csrf", "")}


@app.route("/")
def index():
    if session.get("role") == "admin":
        return redirect(url_for("admin_dashboard"))
    if session.get("role") == "student":
        return redirect(url_for("student_dashboard"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")
        if not name or not email or not password:
            flash("Please complete all required fields.", "danger")
        elif len(password) < 8:
            flash("Password must contain at least 8 characters.", "danger")
        elif password != confirm:
            flash("Passwords do not match.", "danger")
        else:
            try:
                with get_db() as db:
                    db.execute(
                        "INSERT INTO users(full_name,email,password_hash,role,created_at) VALUES(?,?,?,?,?)",
                        (name, email, generate_password_hash(password), "student",
                         datetime.now().strftime("%Y-%m-%d %H:%M"))
                    )
                flash("Your student account has been created. Please sign in.", "success")
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                flash("An account with this email already exists.", "danger")
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with get_db() as db:
            user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["name"] = user["full_name"]
            session["role"] = user["role"]
            session["_csrf"] = secrets.token_hex(16)
            flash(f"Welcome back, {user['full_name'].split()[0]}!", "success")
            return redirect(url_for("admin_dashboard" if user["role"] == "admin" else "student_dashboard"))
        flash("Invalid email or password.", "danger")
    return render_template("login.html")


@app.route("/logout", methods=["POST"])
@login_required()
def logout():
    session.clear()
    flash("You have been signed out.", "success")
    return redirect(url_for("login"))


@app.route("/student")
@login_required("student")
def student_dashboard():
    with get_db() as db:
        complaints = db.execute(
            "SELECT * FROM complaints WHERE student_id=? ORDER BY id DESC",
            (session["user_id"],)
        ).fetchall()
    stats = {
        "total": len(complaints),
        "pending": sum(c["status"] == "Pending" for c in complaints),
        "progress": sum(c["status"] == "In Progress" for c in complaints),
        "resolved": sum(c["status"] == "Resolved" for c in complaints),
    }
    return render_template("student_dashboard.html", complaints=complaints, stats=stats)


@app.route("/complaints/new", methods=["GET", "POST"])
@login_required("student")
def new_complaint():
    categories = ["Classroom", "Laboratory", "Furniture", "Electricity", "Internet", "Other"]
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        category = request.form.get("category", "")
        location = request.form.get("location", "").strip()
        description = request.form.get("description", "").strip()
        if not title or category not in categories or not location or not description:
            flash("Please complete every field using a valid category.", "danger")
        elif len(title) > 100 or len(description) > 1200:
            flash("Title must be under 100 characters and description under 1,200 characters.", "danger")
        else:
            now = datetime.now().strftime("%Y-%m-%d %H:%M")
            with get_db() as db:
                db.execute("""
                    INSERT INTO complaints(student_id,title,category,location,description,status,created_at,updated_at)
                    VALUES(?,?,?,?,?,'Pending',?,?)
                """, (session["user_id"], title, category, location, description, now, now))
            flash("Complaint submitted successfully.", "success")
            return redirect(url_for("student_dashboard"))
    return render_template("new_complaint.html", categories=categories)


@app.route("/admin")
@login_required("admin")
def admin_dashboard():
    search = request.args.get("q", "").strip()
    status = request.args.get("status", "").strip()
    query = """
        SELECT complaints.*, users.full_name, users.email
        FROM complaints JOIN users ON complaints.student_id = users.id
        WHERE 1=1
    """
    params = []
    if search:
        query += " AND (complaints.title LIKE ? OR complaints.location LIKE ? OR users.full_name LIKE ?)"
        params.extend([f"%{search}%"] * 3)
    allowed_statuses = ["Pending", "In Progress", "Resolved", "Rejected"]
    if status in allowed_statuses:
        query += " AND complaints.status = ?"
        params.append(status)
    query += " ORDER BY complaints.id DESC"
    with get_db() as db:
        complaints = db.execute(query, params).fetchall()
        all_rows = db.execute("SELECT status, COUNT(*) AS total FROM complaints GROUP BY status").fetchall()
        total = db.execute("SELECT COUNT(*) FROM complaints").fetchone()[0]
        student_count = db.execute("SELECT COUNT(*) FROM users WHERE role='student'").fetchone()[0]
    counts = {row["status"]: row["total"] for row in all_rows}
    stats = {
        "total": total,
        "pending": counts.get("Pending", 0),
        "progress": counts.get("In Progress", 0),
        "resolved": counts.get("Resolved", 0),
        "rejected": counts.get("Rejected", 0),
        "students": student_count,
    }
    return render_template("admin_dashboard.html", complaints=complaints, stats=stats,
                           selected_status=status, search=search)


@app.route("/admin/complaint/<int:complaint_id>", methods=["POST"])
@login_required("admin")
def update_complaint(complaint_id):
    status = request.form.get("status", "")
    note = request.form.get("admin_note", "").strip()
    allowed = ["Pending", "In Progress", "Resolved", "Rejected"]
    if status not in allowed:
        flash("Please select a valid status.", "danger")
    else:
        with get_db() as db:
            result = db.execute(
                "UPDATE complaints SET status=?, admin_note=?, updated_at=? WHERE id=?",
                (status, note[:500], datetime.now().strftime("%Y-%m-%d %H:%M"), complaint_id)
            )
        if result.rowcount:
            flash("Complaint status updated.", "success")
        else:
            flash("Complaint could not be found.", "danger")
    return redirect(url_for("admin_dashboard"))


@app.errorhandler(403)
def forbidden(_error):
    return render_template("error.html", code=403, message="You do not have permission to view this page."), 403


@app.errorhandler(400)
def bad_request(error):
    return render_template("error.html", code=400, message=getattr(error, "description", "Bad request.")), 400


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
