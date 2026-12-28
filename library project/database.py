# database.py - Database layer: the only file that talks to library.db
import sqlite3
import os
DB_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library.db")


def run(sql, params=()):
    """INSERT / UPDATE / DELETE / CREATE / DROP"""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_Keys = ON")
    cur.execute(sql, params)
    conn.commit()
    conn.close()


def query(sql, params=()):
    """SELECT -> list of tuples"""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_Keys = ON")
    cur.execute(sql, params)
    rows = cur.fetchall()
    conn.close()
    return rows
