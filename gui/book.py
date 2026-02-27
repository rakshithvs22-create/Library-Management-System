from tkinter import *
from tkinter import ttk, messagebox
from database.db import get_connection


class BookWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Book Management")
        self.root.geometry("900x550")

        # ================= INPUT SECTION =================
        Label(root, text="Book ID").place(x=20, y=20)
        self.id = Entry(root)
        self.id.place(x=120, y=20)

        Label(root, text="Title").place(x=20, y=60)
        self.title = Entry(root)
        self.title.place(x=120, y=60)

        Label(root, text="Author").place(x=20, y=100)
        self.author = Entry(root)
        self.author.place(x=120, y=100)

        Label(root, text="Genre").place(x=20, y=140)
        self.genre = Entry(root)
        self.genre.place(x=120, y=140)

        Label(root, text="Copies").place(x=20, y=180)
        self.copies = Entry(root)
        self.copies.place(x=120, y=180)

        Label(root, text="Location").place(x=20, y=220)
        self.location = Entry(root)
        self.location.place(x=120, y=220)

        Button(root, text="Add Book", width=15,
               command=self.add_book).place(x=20, y=270)

        Button(root, text="Search", width=15,
               command=self.search_book).place(x=150, y=270)

        Button(root, text="Show All", width=15,
               command=self.show_all_books).place(x=280, y=270)

        Button(root, text="Delete Book", width=15,
               command=self.delete_book).place(x=410, y=270)

        # Copies update
        Label(root, text="Update Copies").place(x=600, y=20)
        self.update_copies_entry = Entry(root)
        self.update_copies_entry.place(x=600, y=50)

        Button(root, text="Add Copies",
               command=lambda: self.update_copies("add")
               ).place(x=600, y=90)

        Button(root, text="Delete Copies",
               command=lambda: self.update_copies("delete")
               ).place(x=600, y=130)

        Button(
            root,
            text="Back to Menu",
            width=15,
            command=self.back_to_menu
        ).place(x=750, y=20)

        # ================= TREEVIEW =================
        self.tree = ttk.Treeview(
            root,
            columns=("ID", "Title", "Author", "Genre", "Copies", "Location"),
            show="headings"
        )

        for col in ("ID", "Title", "Author", "Genre", "Copies", "Location"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        self.tree.place(x=20, y=320, width=850, height=200)

    # ================= ADD BOOK =================
    def add_book(self):
        try:
            data = (
                self.id.get(),
                self.title.get(),
                self.author.get(),
                self.genre.get(),
                int(self.copies.get()),
                self.location.get()
            )

            if not all(data):
                messagebox.showerror("Error", "All fields required")
                return

            conn = get_connection()
            conn.execute(
                "INSERT INTO book_info VALUES (?, ?, ?, ?, ?, ?)",
                data
            )
            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Book Added")
            self.show_all_books()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= SEARCH =================
    def search_book(self):
        keyword = (
            self.id.get()
            or self.title.get()
            or self.author.get()
            or self.genre.get()
        )

        if not keyword:
            messagebox.showerror("Error", "Enter at least one field to search")
            return

        conn = get_connection()
        cursor = conn.execute("""
            SELECT * FROM book_info
            WHERE id=? OR title=? OR author=? OR genre=?
        """, (keyword, keyword, keyword, keyword))

        records = cursor.fetchall()
        conn.close()

        self.tree.delete(*self.tree.get_children())

        if not records:
            messagebox.showinfo("Info", "No records found")
            return

        for row in records:
            self.tree.insert("", END, values=row)

    # ================= SHOW ALL =================
    def show_all_books(self):
        conn = get_connection()
        cursor = conn.execute("SELECT * FROM book_info")
        records = cursor.fetchall()
        conn.close()

        self.tree.delete(*self.tree.get_children())

        for row in records:
            self.tree.insert("", END, values=row)

    # ================= DELETE BOOK =================
    def delete_book(self):
        selected = self.tree.focus()

        if not selected:
            messagebox.showerror("Error", "Select a book from table")
            return

        values = self.tree.item(selected, "values")
        book_id = values[0]

        conn = get_connection()

        # Check if issued
        cursor = conn.execute(
            "SELECT * FROM book_issued WHERE book_id=?",
            (book_id,)
        )
        issued = cursor.fetchall()

        if issued:
            messagebox.showerror("Error", "Book is issued. Cannot delete.")
            conn.close()
            return

        conn.execute("DELETE FROM book_info WHERE id=?", (book_id,))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Book Deleted")
        self.show_all_books()

    # ================= UPDATE COPIES =================
    def update_copies(self, action):
        selected = self.tree.focus()

        if not selected:
            messagebox.showerror("Error", "Select a book from table")
            return

        try:
            change = int(self.update_copies_entry.get())
        except:
            messagebox.showerror("Error", "Enter valid number")
            return

        values = self.tree.item(selected, "values")
        book_id = values[0]
        current_copies = int(values[4])

        conn = get_connection()

        if action == "add":
            conn.execute(
                "UPDATE book_info SET copies = copies + ? WHERE id=?",
                (change, book_id)
            )

        elif action == "delete":
            if change > current_copies:
                messagebox.showerror(
                    "Error",
                    "Cannot delete more than available copies"
                )
                conn.close()
                return

            conn.execute(
                "UPDATE book_info SET copies = copies - ? WHERE id=?",
                (change, book_id)
            )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Copies Updated")
        self.show_all_books()

    def back_to_menu(self):
        self.root.destroy()
        from gui.menu import MenuWindow
        from tkinter import Tk
        new_root = Tk()
        MenuWindow(new_root)
        new_root.mainloop()