#Library Management System

#Book information
book_title="Python Basics"
price=500
available=True
category="Programming"

#Display book information
print("Book Title:",book_title)
print("Price:",price)
print("Available:",available)
print("Category:",category)

#Check book availablity
if available :
    print("Book is available.")
else:
    print("Book is Not available.")

#List of 5 books
books = [
    "Python Basics",
    "Data Structure",
    "Database Management",
    "Operating Systems",
    "Computer Networks"
]

#Display all books
print("Library Books:")

for book in books:
    print(book)

## -->Day 2: Functions & OOPs Classes<--

#Function to calculate fine
def calculate_fine(days_late):
    fine = days_late*10
    return fine

fine = calculate_fine(7)                     #Calling the function

print("\nDays Late:",5)
print("Fine:",fine)

#Recursive function
def  gcd(a, b):

    if b==0:                                   #base condition
        return a

    return gcd(b, a % b)                       #recursive call

result = gcd(48, 18)                           #calling the recursive function
print("GCD of 48 and 18:",result)

#Classes & Objects
class Book:         #book class
    def __init__(self, title,author):
        self.title = title
        self.price = author
        self.available = True

    def issue(self):                            #method to issue the book
        self.available = False

b1 = Book("Python Basics", "Guido van Rossum")          #creating a book object

print("Book Title:", b1.title)
print("Author:", b1.price)
print("Available:", b1.available)

b1.issue()                                      #issue the book

print("After issuing:", b1.available)

#Constructor and Destructor
class Member:                                   #member class

    def __init__(self, name,email):             #constructor
        self.name = name
        self.email = email
        print("Member created:",self.name)

    def __del__(self):                          #destructor
        print("Member deleted:",self.name)

member1 = Member("Shadab", "shadab@example.com")

print("Member name:",member1.name)
print("Member email:",member1.email)


## -->Day 3: Inheritance, Encapsulation & Polymorphism<--

#Encapsulation
class accountholder:                            #acountholder class

    def __init__(self, name, password):         #constructor
        self.name = name
        self.__password = password

    def change_password(self, new_password):        #method to change password
        self.__password = new_password
        print("Password changed successfully")

account=accountholder("shadab","old123")            #creating an accountholder object
print("\nAccount Holder:",account.name)


account.change_password("new123")                   #changing password  

#Inheritance
class LibraryBook:

    def __init__(self,title,author):                #parent class
        self.title=title
        self.author=author

    def show_book(self):
        print("Book Title:",self.title)
        print("Book Author:",self.author)

class Ebook(LibraryBook):                               #child class
    pass

ebook=Ebook("Python Basics","Guido van Rossum")         #creating an Ebook object

ebook.show_book()                                       #using method inherited from LibraryBook

#Polymorphism
class BookType:                                     #parent class
    def issue(self):
        print("E-book issued")


class EBookType(BookType):                               #child class

    def issue(self):                                    #same method diffrent behavior
        print("E-book access provided")

book=BookType()                             #creating objects
ebook=EBookType()

book.issue()                              #calling the same method
ebook.issue()

#Abstraction
from abc import ABC, abstractmethod

class LibraryItem(ABC):                            #abstract class
    
    @abstractmethod
    def display_info(self):                         
        pass

class LibraryBookItem(LibraryItem):                     #child class

    def display_info(self):                             
        print("This is a library book.")


item=LibraryBookItem()                            #creating object of child class
item.display_info()


## -->Day 4: Exception Handling & File Handling<--

# Step 1: Exception Handling

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def issue(self):
        try:
            if not self.available:
                raise ValueError("Book is already issued!")

            self.available = False
            print("Book issued successfully!")

        except ValueError as e:
            print("Error:", e)

        else:
            print("Issue completed.")

        finally:
            print("Issue process completed.")


book1 = Book("Python Basics", "Guido van Rossum")
book1.issue()


# Step 2: User-Defined Exceptions

class LibraryError(Exception):
    pass


class MemberNotFoundError(LibraryError):
    def __init__(self, name):
        self.name = name
        super().__init__(f"Member '{name}' not found!")


try:
    raise MemberNotFoundError("Shadab")

except MemberNotFoundError as e:
    print("Error:", e)


# Step 3: File Handling (Write and Read)

books = [
    "Python Basics",
    "Data Structure",
    "Database Management",
    "Operating Systems",
    "Computer Networks"
]

# Write books to file
with open("books.txt", "w") as f:
    for book in books:
        f.write(book + "\n")

print("\nBooks written to file successfully!")

# Read books from file
with open("books.txt", "r") as f:
    content = f.read()

print("\nLibrary Books:")
print(content)


# Step 4: CSV File Handling

import csv

data = [
    ["Title", "Author"],
    ["Python Basics", "Guido van Rossum"],
    ["Java", "James Gosling"],
    ["C++", "Bjarne Stroustrup"]
]

# Write CSV file
with open("books.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)

print("CSV file created successfully!")


# Step 5: Pickle Serialization

import pickle

# Book object
book = Book("Python Basics", "Guido van Rossum")

# Save object in pickle file
with open("book.pkl", "wb") as f:
    pickle.dump(book, f)

print("Book object saved successfully!")

# Load object from pickle file
with open("book.pkl", "rb") as f:
    loaded_book = pickle.load(f)

print("\nUnpickled Book Details:")
print("Title:", loaded_book.title)
print("Author:", loaded_book.author)
print("Available:", loaded_book.available)


## -->>Day: 5 GUI with Tkinter<--
import tkinter as tk
from tkinter import ttk, messagebox

# -------------------------------
# Step 1: Create Main Window
# -------------------------------

root = tk.Tk()
root.title("Library Management System")
root.geometry("800x600")
root.configure(bg="#f0f0f0")

# -------------------------------
# Step 2: Heading and Labels
# -------------------------------

title_label = tk.Label(
    root,
    text="Library Management System",
    font=("Arial", 20, "bold"),
    bg="#f0f0f0"
)
title_label.pack(pady=15)

welcome_label = tk.Label(
    root,
    text="Welcome to Library",
    font=("Arial", 12),
    bg="#f0f0f0"
)
welcome_label.pack(pady=5)

# -------------------------------
# Step 3: Book Form (Grid Layout)
# -------------------------------

form_frame = tk.Frame(root, bg="#f0f0f0")
form_frame.pack(pady=15)

tk.Label(form_frame, text="Book Title:", bg="#f0f0f0").grid(
    row=0, column=0, padx=10, pady=10, sticky="w"
)

title_entry = tk.Entry(form_frame, width=30)
title_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Label(form_frame, text="Author:", bg="#f0f0f0").grid(
    row=1, column=0, padx=10, pady=10, sticky="w"
)

author_entry = tk.Entry(form_frame, width=30)
author_entry.grid(row=1, column=1, padx=10, pady=10)

tk.Label(form_frame, text="Category:", bg="#f0f0f0").grid(
    row=2, column=0, padx=10, pady=10, sticky="w"
)

category_box = ttk.Combobox(
    form_frame,
    values=["Programming", "Database", "Networking", "Other"],
    width=27,
    state="readonly"
)
category_box.grid(row=2, column=1, padx=10, pady=10)
category_box.set("Programming")

# -------------------------------
# Step 4: Listbox
# -------------------------------

tk.Label(
    root,
    text="Available Books",
    font=("Arial", 14, "bold"),
    bg="#f0f0f0"
).pack(pady=5)

book_list = tk.Listbox(root, width=65, height=8)
book_list.pack(pady=10)

books = [
    "Python Basics",
    "Data Structure",
    "Database Management",
    "Operating Systems",
    "Computer Networks"
]

for book in books:
    book_list.insert(tk.END, book)

# -------------------------------
# Step 5: Event Handling
# -------------------------------

def add_book():
    title = title_entry.get()
    author = author_entry.get()
    category = category_box.get()

    if title == "" or author == "":
        messagebox.showwarning(
            "Warning", "Please enter book title and author!"
        )
        return

    book_list.insert(
        tk.END,
        f"{title} - {author} ({category})"
    )

    messagebox.showinfo(
        "Success", "Book added successfully!"
    )

    title_entry.delete(0, tk.END)
    author_entry.delete(0, tk.END)


def search_book(event=None):
    search = search_entry.get().lower()

    book_list.delete(0, tk.END)

    for book in books:
        if search in book.lower():
            book_list.insert(tk.END, book)


def show_selected():
    selected = book_list.curselection()

    if selected:
        book = book_list.get(selected[0])
        messagebox.showinfo("Selected Book", book)
    else:
        messagebox.showwarning(
            "Warning", "Please select a book!"
        )


# -------------------------------
# Step 6: Buttons
# -------------------------------

button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=10)

add_button = tk.Button(
    button_frame,
    text="Add Book",
    command=add_book,
    width=15
)
add_button.grid(row=0, column=0, padx=10)

select_button = tk.Button(
    button_frame,
    text="View Selected",
    command=show_selected,
    width=15
)
select_button.grid(row=0, column=1, padx=10)

# -------------------------------
# Step 7: Search Box + Key Event
# -------------------------------

search_frame = tk.Frame(root, bg="#f0f0f0")
search_frame.pack(pady=10)

tk.Label(
    search_frame,
    text="Search Book:",
    bg="#f0f0f0"
).grid(row=0, column=0, padx=5)

search_entry = tk.Entry(search_frame, width=30)
search_entry.grid(row=0, column=1, padx=5)

search_entry.bind("<KeyRelease>", search_book)

# -------------------------------
# Step 8: Mouse Event
# -------------------------------

def on_click(event):
    print("Clicked at:", event.x, event.y)

select_button.bind("<Button-1>", on_click)

# -------------------------------
# Step 9: Run Application
# -------------------------------

root.mainloop()
