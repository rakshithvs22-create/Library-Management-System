from tkinter import *
import database.databaseTables

database.databaseTables.connect()

def add_book():
    title = title_text.get()
    author = author_text.get()
    year = year_text.get()

    if title == "" or author == "":
        print("Title & Author required")
        return

    database.databaseTables.insert_book(title, author, year)

    title_entry.delete(0, END)
    author_entry.delete(0, END)
    year_entry.delete(0, END)

    print("Book added")


# Main window
window = Tk()
window.title("Library Management")
window.geometry("400x250")

# Labels
Label(window, text="Title").pack()
Label(window, text="Author").pack()
Label(window, text="Year").pack()

# Entry fields
title_text = StringVar()
author_text = StringVar()
year_text = StringVar()

title_entry = Entry(window, textvariable=title_text)
author_entry = Entry(window, textvariable=author_text)
year_entry = Entry(window, textvariable=year_text)

title_entry.pack()
author_entry.pack()
year_entry.pack()

# Add button
Button(window, text="Add Book", command=add_book).pack(pady=10)

window.mainloop()