import sqlite3

def get_connection():
    # Add timeout to wait if DB is locked
    conn = sqlite3.connect('skill_matcher.db', timeout=10)
    return conn