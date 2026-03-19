from flask import Flask, render_template, request, redirect, session, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "cms_secret_key_123"

def get_db():
    conn = sqlite3.connect("tms.db", timeout=10)
    conn.row_factory = sqlite3.Row
    return conn

# --- HOME PAGE ---
@app.route("/")
def home():
    conn = get_db()
    today = datetime.now().strftime('%Y-%m-%d')
    day_now = datetime.now().strftime('%A')
    rows = conn.execute("""
        SELECT t.*, d.substituted_staff 
        FROM timetable t
        LEFT JOIN daily_updates d ON t.id = d.original_timetable_id AND d.date = ?
        WHERE t.day = ?
    """, (today, day_now)).fetchall()
    conn.close()
    return render_template("dashboard.html", rows=rows, day=day_now)

# --- LOGIN (Fixed Staff Login) ---
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"].strip()
        p = request.form["password"].strip()
        
        if u == "admin" and p == "admin":
            session["user"], session["role"] = "HOD", "admin"
            return redirect("/master")
            
        conn = get_db()
        user = conn.execute("SELECT * FROM staff WHERE name=? AND password=?", (u, p)).fetchone()
        conn.close()
        
        if user:
            session["user"], session["role"] = user['name'], "staff"
            return redirect("/staff_panel")
        flash("Invalid Credentials!")
    return render_template("login.html")

# --- STAFF PANEL (Fixed UndefinedError) ---
@app.route("/staff_panel")
def staff_panel():
    if "user" not in session: return redirect("/login")
    name = session["user"]
    conn = get_db()
    rows = conn.execute("SELECT * FROM timetable WHERE staff = ?", (name,)).fetchall()
    conn.close()
    
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    my_schedule = {d: {p: '-' for p in range(1, 7)} for d in days}
    for r in rows:
        if r['day'] in my_schedule:
            my_schedule[r['day']][r['period']] = f"{r['subject']} ({r['class_name']})"
            
    return render_template("staff_panel.html", name=name, my_schedule=my_schedule)

@app.route("/mark_attendance", methods=["POST"])
def mark_attendance():
    if "user" not in session: return redirect("/login")
    name, status = session["user"], request.form.get("status")
    today, day_now = datetime.now().strftime('%Y-%m-%d'), datetime.now().strftime('%A')
    
    conn = get_db()
    if status == "Absent":
        periods = conn.execute("SELECT id, period FROM timetable WHERE staff=? AND day=?", (name, day_now)).fetchall()
        for p in periods:
            sub = conn.execute("""
                SELECT name FROM staff WHERE name != ? AND role != 'admin' AND subs_count < 3
                AND name NOT IN (SELECT staff FROM timetable WHERE day=? AND period=?) LIMIT 1
            """, (name, day_now, p['period'])).fetchone()
            sub_name = sub['name'] if sub else "Library"
            if sub: conn.execute("UPDATE staff SET subs_count = subs_count + 1 WHERE name=?", (sub_name,))
            conn.execute("INSERT INTO daily_updates (original_timetable_id, date, substituted_staff) VALUES (?, ?, ?)", (p['id'], today, sub_name))
    conn.commit()
    conn.close()
    return redirect("/staff_panel")

# --- MASTER TABLE (Fixed with Subject & Stable Names) ---
@app.route("/master")
def master():
    if session.get("role") != "admin": return redirect("/login")
    conn = get_db()
    today = datetime.now().strftime('%Y-%m-%d')
    query = """
        SELECT t.class_name, t.day, t.period, t.subject, t.staff AS original_staff, d.substituted_staff 
        FROM timetable t 
        LEFT JOIN daily_updates d ON t.id = d.original_timetable_id AND d.date = ?
    """
    rows = conn.execute(query, (today,)).fetchall()
    
    data = {}
    for r in rows:
        key = (r['class_name'], r['day'])
        if key not in data: data[key] = {i: None for i in range(1, 7)}
        data[key][r['period']] = {'subject': r['subject'], 'original': r['original_staff'], 'sub': r['substituted_staff']}
    conn.close()
    return render_template("master_tt.html", data=data)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)