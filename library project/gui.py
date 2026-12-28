# gui.py - Graphical interface (tkinter). It talks ONLY to api.py
import tkinter as tk
from tkinter import ttk, messagebox
import api

window = tk.Tk()
window.title("Library System")
window.geometry("950x600")

tabs = ttk.Notebook(window)
tabs.pack(fill="both", expand=True)


# ---------- helper functions ----------
def make_table(parent, columns):
    tree = ttk.Treeview(parent, columns=columns, show="headings", height=10)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=130)
    tree.pack(fill="both", expand=True, padx=10, pady=10)
    return tree


def fill_table(tree, rows):
    tree.delete(*tree.get_children())
    for row in rows:
        tree.insert("", "end", values=row)


def make_form(parent, labels):
    """Creates label+entry for each label, returns list of entries."""
    form = tk.Frame(parent)
    form.pack(padx=10, pady=5)
    entries = []
    for i in range(len(labels)):
        tk.Label(form, text=labels[i]).grid(row=0, column=i * 2, padx=3)
        entry = tk.Entry(form, width=14)
        entry.grid(row=0, column=i * 2 + 1, padx=3)
        entries.append(entry)
    return entries


def get_values(entries):
    values = []
    for e in entries:
        values.append(e.get())
    return values


def clear(entries):
    for e in entries:
        e.delete(0, "end")


def show_message(res):
    if res["ok"]:
        messagebox.showinfo("Done", res["message"])
    else:
        messagebox.showerror("Error", res["message"])


# ---------- refresh ----------
def refresh_all():
    fill_table(books_table, api.list_books()["data"])
    fill_table(members_table, api.list_members()["data"])
    fill_table(borrows_table, api.list_borrows()["data"])

    
# ================= Books tab =================
books_tab = tk.Frame(tabs)
tabs.add(books_tab, text="Books")

search_entry = tk.Entry(books_tab, width=30)
search_entry.pack(pady=5)


def search_click():
    fill_table(books_table, api.search_books(search_entry.get())["data"])


tk.Button(books_tab, text="Search (title / author)", command=search_click).pack()
books_table = make_table(books_tab, ("ID", "Title", "Author", "Price", "Borrow copies"))

book_entries = make_form(books_tab, ["Title", "Author", "Price", "Borrow"])


def add_book_click():
    t, a, p, b = get_values(book_entries)  # tuple/list unpacking
    res = api.add_book(t, a, p, b)
    show_message(res)
    if res["ok"]:
        clear(book_entries)
        refresh_all()


def delete_book_click():
    selected = books_table.selection()
    if len(selected) == 0:
        messagebox.showerror("Error", "Select a book first")
        return
    book_id = books_table.item(selected[0])["values"][0]
    show_message(api.delete_book(book_id))
    refresh_all()


buttons = tk.Frame(books_tab)
buttons.pack(pady=5)
tk.Button(buttons, text="Add book", command=add_book_click).grid(row=0, column=0, padx=5)
tk.Button(buttons, text="Delete selected", command=delete_book_click).grid(row=0, column=1, padx=5)
tk.Button(buttons, text="Show all", command=refresh_all).grid(row=0, column=2, padx=5)

# ================= Members tab =================
members_tab = tk.Frame(tabs)
tabs.add(members_tab, text="Members")
members_table = make_table(members_tab, ("ID", "Name", "Phone", "City"))
member_entries = make_form(members_tab, ["Name", "Phone", "City"])


def add_member_click():
    n, p, c = get_values(member_entries)
    res = api.add_member(n, p, c)
    show_message(res)
    if res["ok"]:
        clear(member_entries)
        refresh_all()


tk.Button(members_tab, text="Add member", command=add_member_click).pack(pady=5)

# ================= Borrow tab =================
borrow_tab = tk.Frame(tabs)
tabs.add(borrow_tab, text="Borrow / Return")
borrows_table = make_table(borrow_tab, ("ID", "Member", "Book", "Borrow date", "Return date", "Status"))

tk.Label(borrow_tab, text="Borrow a book").pack()
borrow_entries = make_form(borrow_tab, ["Member id", "Book id", "Date"])


def borrow_click():
    m, b, d = get_values(borrow_entries)
    res = api.borrow(m, b, d)
    show_message(res)
    if res["ok"]:
        clear(borrow_entries)
        refresh_all()


tk.Button(borrow_tab, text="Borrow", command=borrow_click).pack(pady=3)

tk.Label(borrow_tab, text="Return a book").pack()
return_entries = make_form(borrow_tab, ["Borrow id", "Return date"])


def return_click():
    i, d = get_values(return_entries)
    res = api.give_back(i, d)
    show_message(res)
    if res["ok"]:
        clear(return_entries)
        refresh_all()


tk.Button(borrow_tab, text="Return", command=return_click).pack(pady=3)
refresh_all()
window.mainloop()
