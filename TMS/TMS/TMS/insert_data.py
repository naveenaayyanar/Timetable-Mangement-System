import sqlite3

staff_map = {
"PC":"Arya","MATH":"Kavya","DCF":"Vivek","BC":"Yuhashini","CO":"Yuvasri","CL":"Kannan",

"DS":"Archana","DBMS":"Arya","OS":"Kavya","CN":"Vivek","WT":"Yuhashini","PLAB":"Kannan",

"AI":"Yuvasri","ML":"Archana","CC":"Arya","CS":"Kavya","MAD":"Vivek","PRJ":"Yuhashini",

"IS":"Arya","DTS":"Yuvasri","MS":"Vivek","ADS":"Archana",

"MLDL":"Yuvasri","CLD":"Archana","CSEH":"Arya","DSBD":"Kavya","MPI":"Yuhashini","MADF":"Vivek"
}

conn = sqlite3.connect("tms.db")
cur = conn.cursor()

cur.execute("DELETE FROM timetable")

data = [

# ---------------- I BCA ----------------
("I BCA","Monday",1,"DCF"),("I BCA","Monday",2,"CL"),("I BCA","Monday",3,"PC"),
("I BCA","Monday",4,"CO"),("I BCA","Monday",5,"MATH"),("I BCA","Monday",6,"BC"),

("I BCA","Tuesday",1,"MATH"),("I BCA","Tuesday",2,"DCF"),("I BCA","Tuesday",3,"CO"),
("I BCA","Tuesday",4,"CL"),("I BCA","Tuesday",5,"PC"),("I BCA","Tuesday",6,"BC"),

("I BCA","Wednesday",1,"MATH"),("I BCA","Wednesday",2,"CL"),("I BCA","Wednesday",3,"PC"),
("I BCA","Wednesday",4,"CO"),("I BCA","Wednesday",5,"DCF"),("I BCA","Wednesday",6,"BC"),

("I BCA","Thursday",1,"PC"),("I BCA","Thursday",2,"BC"),("I BCA","Thursday",3,"CO"),
("I BCA","Thursday",4,"MATH"),("I BCA","Thursday",5,"DCF"),("I BCA","Thursday",6,"CL"),

("I BCA","Friday",1,"CO"),("I BCA","Friday",2,"PC"),("I BCA","Friday",3,"DCF"),
("I BCA","Friday",4,"CL"),("I BCA","Friday",5,"MATH"),("I BCA","Friday",6,"BC"),

# ---------------- II BCA ----------------
("II BCA","Monday",1,"OS"),("II BCA","Monday",2,"WT"),("II BCA","Monday",3,"DS"),
("II BCA","Monday",4,"PLAB"),("II BCA","Monday",5,"CN"),("II BCA","Monday",6,"DBMS"),

("II BCA","Tuesday",1,"WT"),("II BCA","Tuesday",2,"PLAB"),("II BCA","Tuesday",3,"OS"),
("II BCA","Tuesday",4,"CN"),("II BCA","Tuesday",5,"DS"),("II BCA","Tuesday",6,"DBMS"),

("II BCA","Wednesday",1,"CN"),("II BCA","Wednesday",2,"DS"),("II BCA","Wednesday",3,"OS"),
("II BCA","Wednesday",4,"DBMS"),("II BCA","Wednesday",5,"WT"),("II BCA","Wednesday",6,"PLAB"),

("II BCA","Thursday",1,"OS"),("II BCA","Thursday",2,"PLAB"),("II BCA","Thursday",3,"DS"),
("II BCA","Thursday",4,"CN"),("II BCA","Thursday",5,"DBMS"),("II BCA","Thursday",6,"WT"),

("II BCA","Friday",1,"CN"),("II BCA","Friday",2,"WT"),("II BCA","Friday",3,"OS"),
("II BCA","Friday",4,"DS"),("II BCA","Friday",5,"PLAB"),("II BCA","Friday",6,"DBMS"),

# ---------------- III BCA ----------------
("III BCA","Monday",1,"CC"),("III BCA","Monday",2,"CS"),("III BCA","Monday",3,"PRJ"),
("III BCA","Monday",4,"ML"),("III BCA","Monday",5,"AI"),("III BCA","Monday",6,"MAD"),

("III BCA","Tuesday",1,"CC"),("III BCA","Tuesday",2,"CS"),("III BCA","Tuesday",3,"PRJ"),
("III BCA","Tuesday",4,"ML"),("III BCA","Tuesday",5,"MAD"),("III BCA","Tuesday",6,"AI"),

("III BCA","Wednesday",1,"ML"),("III BCA","Wednesday",2,"AI"),("III BCA","Wednesday",3,"PRJ"),
("III BCA","Wednesday",4,"CS"),("III BCA","Wednesday",5,"CC"),("III BCA","Wednesday",6,"MAD"),

("III BCA","Thursday",1,"MAD"),("III BCA","Thursday",2,"CC"),("III BCA","Thursday",3,"CS"),
("III BCA","Thursday",4,"ML"),("III BCA","Thursday",5,"PRJ"),("III BCA","Thursday",6,"AI"),

("III BCA","Friday",1,"PRJ"),("III BCA","Friday",2,"ML"),("III BCA","Friday",3,"AI"),
("III BCA","Friday",4,"CC"),("III BCA","Friday",5,"MAD"),("III BCA","Friday",6,"CS"),

# ---------------- I MCA ----------------
("I MCA","Monday",1,"PRJ"),("I MCA","Monday",2,"IS"),("I MCA","Monday",3,"DS"),
("I MCA","Monday",4,"MS"),("I MCA","Monday",5,"ADS"),("I MCA","Monday",6,"DTS"),

("I MCA","Tuesday",1,"MS"),("I MCA","Tuesday",2,"IS"),("I MCA","Tuesday",3,"ADS"),
("I MCA","Tuesday",4,"PRJ"),("I MCA","Tuesday",5,"DTS"),("I MCA","Tuesday",6,"DS"),

("I MCA","Wednesday",1,"IS"),("I MCA","Wednesday",2,"MS"),("I MCA","Wednesday",3,"DTS"),
("I MCA","Wednesday",4,"PRJ"),("I MCA","Wednesday",5,"DS"),("I MCA","Wednesday",6,"ADS"),

("I MCA","Thursday",1,"PRJ"),("I MCA","Thursday",2,"MS"),("I MCA","Thursday",3,"IS"),
("I MCA","Thursday",4,"DTS"),("I MCA","Thursday",5,"DS"),("I MCA","Thursday",6,"ADS"),

("I MCA","Friday",1,"IS"),("I MCA","Friday",2,"DS"),("I MCA","Friday",3,"ADS"),
("I MCA","Friday",4,"MS"),("I MCA","Friday",5,"PRJ"),("I MCA","Friday",6,"DTS"),

# ---------------- II MCA ----------------
("II MCA","Monday",1,"MLDL"),("II MCA","Monday",2,"CLD"),("II MCA","Monday",3,"MADF"),
("II MCA","Monday",4,"CSEH"),("II MCA","Monday",5,"MPI"),("II MCA","Monday",6,"DSBD"),

("II MCA","Tuesday",1,"CLD"),("II MCA","Tuesday",2,"MLDL"),("II MCA","Tuesday",3,"CSEH"),
("II MCA","Tuesday",4,"DSBD"),("II MCA","Tuesday",5,"MPI"),("II MCA","Tuesday",6,"MADF"),

("II MCA","Wednesday",1,"MPI"),("II MCA","Wednesday",2,"CSEH"),("II MCA","Wednesday",3,"MADF"),
("II MCA","Wednesday",4,"CLD"),("II MCA","Wednesday",5,"MLDL"),("II MCA","Wednesday",6,"DSBD"),

("II MCA","Thursday",1,"CLD"),("II MCA","Thursday",2,"DSBD"),("II MCA","Thursday",3,"MADF"),
("II MCA","Thursday",4,"MPI"),("II MCA","Thursday",5,"MLDL"),("II MCA","Thursday",6,"CSEH"),

("II MCA","Friday",1,"DSBD"),("II MCA","Friday",2,"MADF"),("II MCA","Friday",3,"CSEH"),
("II MCA","Friday",4,"MPI"),("II MCA","Friday",5,"MLDL"),("II MCA","Friday",6,"CLD"),
]

final_data = []

for cls, day, period, sub in data:
    staff = staff_map.get(sub, "Unknown")
    final_data.append((cls, day, period, sub, staff))

cur.executemany("""
INSERT INTO timetable (class_name, day, period, subject, staff)
VALUES (?, ?, ?, ?, ?)
""", final_data)

conn.commit()
conn.close()

print("✅ FULL TIMETABLE INSERTED WITH STAFF")