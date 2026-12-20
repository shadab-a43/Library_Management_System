
import sqlite3

# --------------------------------
# Step 1: Connect to SQLite
# --------------------------------

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

print("SQLite Connected Successfully!")

# --------------------------------
# Step 2: Create Tables
# --------------------------------

cursor.execute("""
    CREATE TABLE IF NOT EXISTS members (
        member_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        phone TEXT,
        address TEXT,
        is_active BOOLEAN DEFAULT 1
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        book_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT,
        total_copies INTEGER DEFAULT 1,
        available_copies INTEGER DEFAULT 1
    )
""")

conn.commit()

print("Tables created successfully!")

# --------------------------------
# Step 3: CREATE - Add Book
# --------------------------------

def add_book(title, author, total_copies):
    if total_copies < 1:
        print("Total copies must be at least 1.")
        return

    cursor.execute("""
        INSERT INTO books
        (title, author, total_copies, available_copies)
        VALUES (?, ?, ?, ?)
    """, (title, author, total_copies, total_copies))

    conn.commit()
    print("Book added successfully!")

# --------------------------------
# Step 4: READ - Display Books
# --------------------------------

def get_all_books():
    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()

    print("\nLibrary Books:")

    for book in records:
        print(book)

# --------------------------------
# Step 5: UPDATE - Update Book
# --------------------------------

def update_book(book_id, title, author):
    cursor.execute("""
        UPDATE books
        SET title = ?, author = ?
        WHERE book_id = ?
    """, (title, author, book_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Book updated successfully!")
    else:
        print("Book not found.")

# --------------------------------
# Step 6: DELETE - Delete Book
# --------------------------------

def delete_book(book_id):
    cursor.execute(
        "DELETE FROM books WHERE book_id = ?",
        (book_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Book deleted successfully!")
    else:
        print("Book not found.")

# --------------------------------
# Step 7: Member Operations
# --------------------------------

def add_member(name, email):
    cursor.execute("""
        INSERT INTO members (name, email)
        VALUES (?, ?)
    """, (name, email))

    conn.commit()
    print("Member added successfully!")

def get_all_members():
    cursor.execute("SELECT * FROM members")
    records = cursor.fetchall()

    print("\nLibrary Members:")

    for member in records:
        print(member)

# --------------------------------
# Step 8: Test Operations
# --------------------------------

# CREATE
# add_book("Python Basics", "Guido van Rossum", 5)
# add_member("Shadab", "shadab@example.com")

# READ
get_all_books()
get_all_members()

# UPDATE
# update_book(1, "Advanced Python", "Guido van Rossum")

# DELETE
# delete_book(1)

# --------------------------------
# Step 9: Close Connection
# --------------------------------

conn.close()

print("\nSQLite Connection Closed!")