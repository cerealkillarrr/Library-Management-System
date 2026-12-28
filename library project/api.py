# api.py - API layer between the GUI and the backend.
# Takes TEXT from the GUI, validates it, converts types, calls backend,
# and always returns a dictionary:  {"ok": True/False, "message": "...", "data": [...]}
import backend


def is_int(text):
    return text.strip().isdigit()


def is_number(text):
    return text.strip().replace(".", "", 1).isdigit()


def result(ok, message, data=None):
    if data is None:
        data = []
    return {"ok": ok, "message": message, "data": data}


def from_backend(pair):
    return result(pair[0], pair[1])


# ---------- Books ----------
def list_books():
    return result(True, "OK", backend.get_books())


def search_books(word):
    word = word.strip()
    if word == "":
        return list_books()
    return result(True, "OK", backend.search_books(word))


def add_book(title, author, price, borrow_copies):
    if title.strip() == "":
        return result(False, "Title is required")
    if not is_number(price):
        return result(False, "Price must be a number")
    if not is_int(borrow_copies):
        return result(False, "Copies must be whole numbers")
    return from_backend(backend.add_book(title.strip(), author.strip(), float(price),
                                         int(borrow_copies)))


def delete_book(book_id):
    if not is_int(str(book_id)):
        return result(False, "Select a book first")
    return from_backend(backend.delete_book(int(book_id)))


# ---------- Members ----------
def list_members():
    return result(True, "OK", backend.get_members())


def add_member(name, phone, city):
    if name.strip() == "":
        return result(False, "Name is required")
    return from_backend(backend.add_member(name.strip(), phone.strip(), city.strip()))


# ---------- Borrow ----------
def borrow(member_id, book_id, date):
    if not is_int(member_id) or not is_int(book_id):
        return result(False, "Member id and Book id must be numbers")
    if date.strip() == "":
        return result(False, "Date is required")
    return from_backend(backend.borrow_book(int(member_id), int(book_id), date.strip()))


def give_back(borrow_id, date):
    if not is_int(borrow_id):
        return result(False, "Borrow id must be a number")
    if date.strip() == "":
        return result(False, "Date is required")
    return from_backend(backend.return_book(int(borrow_id), date.strip()))


def list_borrows():
    return result(True, "OK", backend.get_borrows())
