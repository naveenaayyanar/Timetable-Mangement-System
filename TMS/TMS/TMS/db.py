import sqlite3

def init_db():
    conn = sqlite3.connect("tms.db")
    
    # 1. Staff Table (for logins)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS staff (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        password TEXT DEFAULT '123@cms',
        role TEXT DEFAULT 'staff',
        subs_count INTEGER DEFAULT 0
    )""")

    # 2. Timetable Table (Fixed Schedule)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS timetable (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        class_name TEXT,
        day TEXT,
        period INTEGER,
        subject TEXT,
        staff TEXT
    )""")

    # 3. Daily Updates Table (Substitutions)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS daily_updates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        original_timetable_id INTEGER,
        date TEXT,
        substituted_staff TEXT
    )""")

    # 4. Attendance Logs
    conn.execute("""
    CREATE TABLE IF NOT EXISTS attendance_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        staff_name TEXT,
        status TEXT,
        date TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )""")

    # Add Default Admin
    try:
        conn.execute("INSERT INTO staff (name, password, role) VALUES ('admin', 'admin', 'admin')")
    except: pass
    
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully.")

if __name__ == "__main__":
    init_db()