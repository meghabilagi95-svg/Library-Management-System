import sqlite3
import csv
from faker import Faker

fake = Faker()

def connect_db():
    """Connect to the SQLite3 database (creates it if it doesn't exist)."""
    try:
        return sqlite3.connect('library.db')
    except sqlite3.Error as e:
        print(f"Database connection error: {e}")
        return None

def create_tables():
    """Create tables in the database if they do not already exist."""
    conn = connect_db()
    if conn is None:
        return  # Exit if connection failed

    cursor = conn.cursor()

    # Create Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    ''')
    
    # Create Books table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Books (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT,
            price REAL,
            availability TEXT
        )
    ''')

    # Create Members table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Members (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            membership_type TEXT,
            expiry_date TEXT
        )
    ''')

    conn.commit()

    # Populate the Books table with fake data if empty
    cursor.execute('SELECT COUNT(*) FROM Books')
    if cursor.fetchone()[0] == 0:
        for _ in range(10):  # Generate 10 fake books
            title = fake.catch_phrase()
            author = fake.name()
            price = round(fake.random_number(digits=2), 2)
            availability = fake.random_element(elements=("Available", "Checked Out"))
            add_book(title, author, price, availability)

    # Populate the Members table with fake data if empty
    cursor.execute('SELECT COUNT(*) FROM Members')
    if cursor.fetchone()[0] == 0:
        for _ in range(10):  # Generate 10 fake members
            name = fake.name()
            membership_type = fake.random_element(elements=("Basic", "Premium", "VIP"))
            expiry_date = fake.date_between(start_date='today', end_date='+1y').isoformat()
            add_member(name, membership_type, expiry_date)

    conn.close()

def add_book(title, author, price, availability):
    """Add a new book to the database."""
    conn = connect_db()
    if conn is None:
        return  # Exit if connection failed

    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO Books (title, author, price, availability)
        VALUES (?, ?, ?, ?)
    ''', (title, author, price, availability))
    conn.commit()
    conn.close()

def add_member(name, membership_type, expiry_date):
    """Add a new member to the database."""
    conn = connect_db()
    if conn is None:
        return  # Exit if connection failed

    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO Members (name, membership_type, expiry_date)
        VALUES (?, ?, ?)
    ''', (name, membership_type, expiry_date))
    conn.commit()
    conn.close()

def retrieve_books():
    """Retrieve all books from the database."""
    conn = connect_db()
    if conn is None:
        return []  # Return an empty list if connection failed

    cursor = conn.cursor()
    cursor.execute('SELECT * FROM Books')
    books = cursor.fetchall()
    conn.close()
    return books

def retrieve_members():
    """Retrieve all members from the database."""
    conn = connect_db()
    if conn is None:
        return []  # Return an empty list if connection failed

    cursor = conn.cursor()
    cursor.execute('SELECT * FROM Members')
    members = cursor.fetchall()
    conn.close()
    return members
def delete_book(book_id):
    """Delete a book from the database."""
    conn = connect_db()
    if conn is None:
        return  # Exit if connection failed

    cursor = conn.cursor()
    cursor.execute('DELETE FROM Books WHERE id = ?', (book_id,))
    conn.commit()
    conn.close()

def delete_member(member_id):
    """Delete a member from the database."""
    conn = connect_db()
    if conn is None:
        return  # Exit if connection failed

    cursor = conn.cursor()
    cursor.execute('DELETE FROM Members WHERE id = ?', (member_id,))
    conn.commit()
    conn.close()


def update_book(book_id, title, author, price, availability):
    """Update a book's details in the database."""
    conn = connect_db()
    if conn is None:
        return  # Exit if connection failed

    cursor = conn.cursor()
    cursor.execute('''
        UPDATE Books
        SET title = ?, author = ?, price = ?, availability = ?
        WHERE id = ?
    ''', (title, author, price, availability, book_id))
    conn.commit()
    conn.close()

def update_member(member_id, name, membership_type, expiry_date):
    """Update a member's details in the database."""
    conn = connect_db()
    if conn is None:
        return  # Exit if connection failed

    cursor = conn.cursor()
    cursor.execute('''
        UPDATE Members
        SET name = ?, membership_type = ?, expiry_date = ?
        WHERE id = ?
    ''', (name, membership_type, expiry_date, member_id))
    conn.commit()
    conn.close()

def generate_books_report(file_name):
    """Generate a CSV report of all books."""
    books = retrieve_books()
    with open(file_name, 'w', newline='') as csvfile:
        fieldnames = ['id', 'title', 'author', 'price', 'availability']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for book in books:
            writer.writerow({'id': book[0], 'title': book[1], 'author': book[2], 'price': book[3], 'availability': book[4]})

def generate_members_report(file_name):
    """Generate a CSV report of all members."""
    members = retrieve_members()
    with open(file_name, 'w', newline='') as csvfile:
        fieldnames = ['id', 'name', 'membership_type', 'expiry_date']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for member in members:
            writer.writerow({'id': member[0], 'name': member[1], 'membership_type': member[2], 'expiry_date': member[3]})