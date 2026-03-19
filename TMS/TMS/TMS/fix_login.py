import sqlite3

def sync_staff():
    conn = sqlite3.connect("tms.db")
    cur = conn.cursor()
    
    print("Syncing staff names from Timetable to Staff table...")
    
    # This replaces the sqlite3 command that failed in your terminal
    query = """
    INSERT INTO staff (name, password, role) 
    SELECT DISTINCT staff, '123@cms', 'staff' 
    FROM timetable 
    WHERE staff NOT IN (SELECT name FROM staff);
    """
    
    try:
        cur.execute(query)
        conn.commit()
        print(f"✅ Success! {cur.rowcount} new staff accounts created.")
        
        # Show the list of people who can now log in
        print("\n--- Current Registered Staff (Login Names) ---")
        users = cur.execute("SELECT name, password FROM staff").fetchall()
        for u in users:
            print(f"Username: {u[0]}  |  Password: {u[1]}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    sync_staff()