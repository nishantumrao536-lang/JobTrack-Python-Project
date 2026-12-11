from flask import Flask, render_template, request, redirect, url_for, flash, Response
import sqlite3
import csv
import io
from datetime import date

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DATABASE = "jobtrack.db"

STATUSES = ["Applied", "Interview", "Selected", "Rejected"]

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                location TEXT,
                applied_on TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Applied',
                job_link TEXT,
                notes TEXT
            )
        """)
        conn.commit()

@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "").strip()

    query = "SELECT * FROM applications WHERE 1=1"
    params = []
    if search:
        query += " AND (company LIKE ? OR role LIKE ? OR location LIKE ?)"
        term = f"%{search}%"
        params.extend([term, term, term])
    if status_filter in STATUSES:
        query += " AND status = ?"
        params.append(status_filter)
    query += " ORDER BY applied_on DESC, id DESC"

    with get_db_connection() as conn:
        applications = conn.execute(query, params).fetchall()
        total = conn.execute("SELECT COUNT(*) FROM applications").fetchone()[0]
        counts = {
            status: conn.execute(
                "SELECT COUNT(*) FROM applications WHERE status = ?", (status,)
            ).fetchone()[0]
            for status in STATUSES
        }

    return render_template(
        "index.html",
        applications=applications,
        total=total,
        counts=counts,
        statuses=STATUSES,
        search=search,
        status_filter=status_filter
    )

@app.route("/add", methods=["GET", "POST"])
def add_application():
    if request.method == "POST":
        company = request.form.get("company", "").strip()
        role = request.form.get("role", "").strip()
        location = request.form.get("location", "").strip()
        applied_on = request.form.get("applied_on", "").strip()
        status = request.form.get("status", "Applied")
        job_link = request.form.get("job_link", "").strip()
        notes = request.form.get("notes", "").strip()

        if not company or not role or not applied_on:
            flash("Company, job role and application date are required.", "error")
            return render_template("form.html", statuses=STATUSES, today=date.today().isoformat())

        if status not in STATUSES:
            status = "Applied"

        with get_db_connection() as conn:
            conn.execute("""
                INSERT INTO applications
                (company, role, location, applied_on, status, job_link, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (company, role, location, applied_on, status, job_link, notes))
            conn.commit()

        flash("Application added successfully!", "success")
        return redirect(url_for("index"))

    return render_template("form.html", statuses=STATUSES, today=date.today().isoformat())

@app.route("/edit/<int:application_id>", methods=["GET", "POST"])
def edit_application(application_id):
    with get_db_connection() as conn:
        application = conn.execute(
            "SELECT * FROM applications WHERE id = ?", (application_id,)
        ).fetchone()

    if application is None:
        flash("Application not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        company = request.form.get("company", "").strip()
        role = request.form.get("role", "").strip()
        applied_on = request.form.get("applied_on", "").strip()
        status = request.form.get("status", "Applied")
        if not company or not role or not applied_on:
            flash("Company, job role and application date are required.", "error")
            return render_template("form.html", application=application,
                                   statuses=STATUSES, today=date.today().isoformat())

        if status not in STATUSES:
            status = "Applied"

        values = (
            company, role, request.form.get("location", "").strip(), applied_on,
            status, request.form.get("job_link", "").strip(),
            request.form.get("notes", "").strip(), application_id
        )
        with get_db_connection() as conn:
            conn.execute("""
                UPDATE applications
                SET company=?, role=?, location=?, applied_on=?, status=?,
                    job_link=?, notes=?
                WHERE id=?
            """, values)
            conn.commit()

        flash("Application updated successfully!", "success")
        return redirect(url_for("index"))

    return render_template("form.html", application=application,
                           statuses=STATUSES, today=date.today().isoformat())

@app.post("/delete/<int:application_id>")
def delete_application(application_id):
    with get_db_connection() as conn:
        conn.execute("DELETE FROM applications WHERE id = ?", (application_id,))
        conn.commit()
    flash("Application deleted.", "success")
    return redirect(url_for("index"))

@app.route("/export")
def export_csv():
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Company", "Role", "Location", "Applied On", "Status", "Job Link", "Notes"])
    with get_db_connection() as conn:
        rows = conn.execute("""
            SELECT company, role, location, applied_on, status, job_link, notes
            FROM applications ORDER BY applied_on DESC
        """).fetchall()
    for row in rows:
        writer.writerow(list(row))
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=job_applications.csv"}
    )

init_db()

if __name__ == "__main__":
    app.run(debug=True)
