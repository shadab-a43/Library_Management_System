
import mysql.connector
from mysql.connector import Error
from getpass import getpass

DB_PASSWORD = getpass("Enter MySQL root password: ")

# --------------------------------
# Step 1: Connect to MySQL
# --------------------------------

try:
    # First connect to MySQL server
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=DB_PASSWORD
    )

    cursor = conn.cursor()

    # Create database
    cursor.execute(
        "CREATE DATABASE IF NOT EXISTS library_management"
    )

    cursor.close()
    conn.close()

    # Connect to library database
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=DB_PASSWORD,
        database="library_management"
    )

    cursor = conn.cursor()

    print("MySQL Connected Successfully!")

    # Show MySQL version
    cursor.execute("SELECT VERSION()")
    print("MySQL Version:", cursor.fetchone()[0])

    # --------------------------------
    # Step 2: Create Database Tables
    # --------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS members (
            member_id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            phone VARCHAR(15),
            address TEXT,
            is_active BOOLEAN DEFAULT TRUE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id INT PRIMARY KEY AUTO_INCREMENT,
            title VARCHAR(255) NOT NULL,
            author VARCHAR(100),
            total_copies INT DEFAULT 1,
            available_copies INT DEFAULT 1
        )
    """)

    conn.commit()

    print("\nTables created successfully!")

    # --------------------------------
    # Step 3: CREATE - Add Book
    # --------------------------------

    def add_book(title, author, total_copies):
        if total_copies < 1:
            print("Total copies must be at least 1.")
            return

        query = """
            INSERT INTO books
            (title, author, total_copies, available_copies)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (title, author, total_copies, total_copies)
        )

        conn.commit()
        print("Book added successfully!")

    # --------------------------------
    # Step 4: READ - Display Books
    # --------------------------------

    def get_all_books():
        cursor.execute("SELECT * FROM books")
        records = cursor.fetchall()

        print("\nLibrary Books:")

        if not records:
            print("No books found.")
            return

        for book in records:
            print(
                "ID:", book[0],
                "| Title:", book[1],
                "| Author:", book[2],
                "| Total Copies:", book[3],
                "| Available:", book[4]
            )

    # --------------------------------
    # Step 5: UPDATE - Update Book
    # --------------------------------

    def update_book(book_id, title, author):
        cursor.execute("""
            UPDATE books
            SET title = %s, author = %s
            WHERE book_id = %s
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
            "DELETE FROM books WHERE book_id = %s",
            (book_id,)
        )

        conn.commit()

        if cursor.rowcount > 0:
            print("Book deleted successfully!")
        else:
            print("Book not found.")

    # --------------------------------
    # Step 7: Member CRUD
    # --------------------------------

    def add_member(name, email):
        cursor.execute("""
            INSERT INTO members (name, email)
            VALUES (%s, %s)
        """, (name, email))

        conn.commit()
        print("Member added successfully!")

    def get_all_members():
        cursor.execute("SELECT * FROM members")
        records = cursor.fetchall()

        print("\nLibrary Members:")

        for member in records:
            print(member)

    def update_member(member_id, name):
        cursor.execute("""
            UPDATE members
            SET name = %s
            WHERE member_id = %s
        """, (name, member_id))

        conn.commit()

        if cursor.rowcount > 0:
            print("Member updated successfully!")
        else:
            print("Member not found.")

    def delete_member(member_id):
        cursor.execute(
            "DELETE FROM members WHERE member_id = %s",
            (member_id,)
        )

        conn.commit()

        if cursor.rowcount > 0:
            print("Member deleted successfully!")
        else:
            print("Member not found.")

    # --------------------------------
    # Step 8: Test CRUD Operations
    # --------------------------------

    # CREATE
    add_book("Python Basics", "Guido van Rossum", 5)
    add_member("Shadab", "shadab@example.com")

    # READ
    get_all_books()
    get_all_members()

    # UPDATE
    # update_book(1, "Advanced Python", "Guido van Rossum")
    # update_member(1, "Shadab Khan")

    # DELETE
    # delete_book(1)
    # delete_member(1)

except Error as e:
    print("Database Error:", e)

finally:
    if 'cursor' in locals() and cursor:
        cursor.close()

    if 'conn' in locals() and conn.is_connected():
        conn.close()
        print("\nMySQL Connection Closed.")