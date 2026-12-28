# setup_db.py - creates library.db (run once, or to reset the data)
import database as db

db.run("DROP TABLE IF EXISTS Borrows")
db.run("DROP TABLE IF EXISTS Members")
db.run("DROP TABLE IF EXISTS Books")

db.run("""CREATE TABLE Books (
    book_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT,
    price REAL,
    borrow_copies INTEGER
)""")

db.run("""CREATE TABLE Members (
    member_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT,
    city TEXT
)""")

db.run("""CREATE TABLE Borrows (
    borrow_id INTEGER PRIMARY KEY,
    member_id INTEGER,
    book_id INTEGER,
    borrow_date TEXT,
    return_date TEXT,
    status TEXT,
    FOREIGN KEY (member_id) REFERENCES Members(member_id),
    FOREIGN KEY (book_id) REFERENCES Books(book_id)
)""")

books = [
    (1, "Python Basics", "Ali Hassan", 150, 3),
    (2, "Database Systems", "Sara Ahmed", 200, 2),
    (3, "Intro to Information Systems", "Omar Khaled", 180, 4),
    (4, "Java Programming", "Mona Said", 220, 2),
    (5, "Data Structures", "Taha Talaat", 170, 1),
]
for b in books:
    db.run("INSERT INTO Books VALUES (?, ?, ?, ?, ?, ?)", b)

members = [
    (1, "Ahmed Ali", "01000000001", "Benha"),
    (2, "Mona Samir", "01000000002", "Cairo"),
]
for m in members:
    db.run("INSERT INTO Members VALUES (?, ?, ?, ?)", m)

print("Database created: library.db")
