import sqlite3

def create_database():
    connect=sqlite3.connect("documents.db")
    cursor=connect.cursor()
    cursor.execute(""" CREATE TABLE IF NOT EXISTS documents(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT,
    content TEXT
    )""")

    connect.commit()
    connect.close()

def save_document(filename,content):
    connect=sqlite3.connect("documents.db")
    cursor=connect.cursor()
    cursor.execute(""" INSERT INTO documents(filename, content) VALUES (?,?)""",(filename,content))
    connect.commit()
    connect.close()

def get_all_documents():
    connect=sqlite3.connect("documents.db")
    cursor=connect.cursor()
    cursor.execute("SELECT * from documents")
    rows=cursor.fetchall()
    connect.close()
    return rows
    