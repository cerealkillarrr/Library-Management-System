# backend.py - Business logic (rules). Uses database.py, never prints/inputs.
# Functions that change data return (ok, message).
import database as db


# ---------- Books ----------
def get_books():
    return db.query("SELECT * FROM Books ORDER BY title")


def search_books(word):
    return db.query("SELECT * FROM Books WHERE title LIKE ? OR author LIKE ? ORDER BY title",
                    ("%" + word + "%", "%" + word + "%"))


def add_book(title, author, price, borrow_copies):
    db.run("INSERT INTO Books (title, author, price, borrow_copies) "
           "VALUES (?, ?, ?, ?)", (title, author, price, borrow_copies))
    return True, "Book added"


def delete_book(book_id):
    used = db.query("SELECT borrow_id FROM Borrows WHERE book_id = ?", (book_id,))
    if len(used) > 0:
        return False, "Cannot delete: this book has borrow records"
    db.run("DELETE FROM Books WHERE book_id = ?", (book_id,))
    return True, "Book deleted"


# ---------- Members ----------
def get_members():
    return db.query("SELECT * FROM Members ORDER BY name")


def add_member(name, phone, city):
    db.run("INSERT INTO Members (name, phone, city) VALUES (?, ?, ?)", (name, phone, city))
    return True, "Member added"


# ---------- Borrow ----------
def borrow_book(member_id, book_id, date):
    member = db.query("SELECT * FROM Members WHERE member_id = ?", (member_id,))
    book = db.query("SELECT borrow_copies FROM Books WHERE book_id = ?", (book_id,))
    if len(member) == 0:
        return False, "Member not found"
    if len(book) == 0:
        return False, "Book not found"
    if book[0][0] <= 0:
        return False, "No copies available for borrowing"

    db.run("INSERT INTO Borrows (member_id, book_id, borrow_date, status) "
           "VALUES (?, ?, ?, 'borrowed')", (member_id, book_id, date))
    db.run("UPDATE Books SET borrow_copies = borrow_copies - 1 WHERE book_id = ?", (book_id,))
    return True, "Book borrowed"


def return_book(borrow_id, date):
    rows = db.query("SELECT book_id FROM Borrows WHERE borrow_id = ? AND status = 'borrowed'",
                    (borrow_id,))
    if len(rows) == 0:
        return False, "No active borrow with this id"
    book_id = rows[0][0]
    db.run("UPDATE Borrows SET status = 'returned', return_date = ? WHERE borrow_id = ?",
           (date, borrow_id))
    db.run("UPDATE Books SET borrow_copies = borrow_copies + 1 WHERE book_id = ?", (book_id,))
    return True, "Book returned"


def get_borrows():
    return db.query(
        "SELECT Borrows.borrow_id, Members.name, Books.title, Borrows.borrow_date, "
        "Borrows.return_date, Borrows.status "
        "FROM Borrows, Members, Books "
        "WHERE Borrows.member_id = Members.member_id AND Borrows.book_id = Books.book_id "
        "ORDER BY Borrows.borrow_id")

