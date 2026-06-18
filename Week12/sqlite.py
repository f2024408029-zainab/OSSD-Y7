import sqlite3


con=sqlite3.connect("project.db")
cursor=con.cursor()

cursor.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        age INTEGER,
        city TEXT
    """)


con.commit()
con.close()




