from tkinter import *
from tkinter import ttk, messagebox
from database.db import get_connection

class StudentWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Activity")
        self.root.geometry("750x500")

        # ---------- INPUT SECTION ----------
        Label(root, text="Book ID").place(x=30, y=30)
        self.book_id = Entry(root)
        self.book_id.place(x=120, y=30)

        Label(root, text="Student ID").place(x=30, y=70)
        self.student_id = Entry(root)
        self.student_id.place(x=120, y=70)

        Button(root, text="Issue Book",
               command=self.issue_book).place(x=30, y=120)

        Button(root, text="Return Book",
               command=self.return_book).place(x=130, y=120)

        Button(root, text="Search",
               command=self.search_record).place(x=250, y=120)

        Button(root, text="Show All",
               command=self.show_all_records).place(x=330, y=120)

        Button(
            root,
            text="Back to Menu",
            width=15,
            command=self.back_to_menu
        ).place(x=600, y=20)

        # ---------- TREEVIEW ----------
        self.tree = ttk.Treeview(
            root,
            columns=("Book ID", "Student ID", "Issue Date", "Return Date"),
            show="headings"
        )

        for col in ("Book ID", "Student ID", "Issue Date", "Return Date"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)

        self.tree.place(x=30, y=180, width=680, height=250)

    # ================= ISSUE BOOK =================
    def issue_book(self):
        book_id = self.book_id.get()
        student_id = self.student_id.get()

        if not book_id or not student_id:
            messagebox.showerror("Error", "Fields cannot be empty")
            return

        conn = get_connection()
        cursor = conn.execute(
            "SELECT copies FROM book_info WHERE id=?",
            (book_id,)
        )
        book = cursor.fetchone()

        if not book:
            messagebox.showerror("Error", "Book not found")
            conn.close()
            return

        if book[0] <= 0:
            messagebox.showerror("Error", "No copies available")
            conn.close()
            return

        try:
            conn.execute(
                "INSERT INTO book_issued VALUES (?, ?, date('now'), date('now','+7 day'))",
                (book_id, student_id)
            )
            conn.execute(
                "UPDATE book_info SET copies = copies - 1 WHERE id=?",
                (book_id,)
            )
            conn.commit()
            messagebox.showinfo("Success", "Book Issued Successfully")
        except:
            messagebox.showerror("Error", "Book already issued to this student")

        conn.close()
        self.show_all_records()

    # ================= RETURN BOOK =================
    def return_book(self):
        book_id = self.book_id.get()
        student_id = self.student_id.get()

        if not book_id or not student_id:
            messagebox.showerror("Error", "Fields cannot be empty")
            return

        conn = get_connection()

        cursor = conn.execute(
            "SELECT * FROM book_issued WHERE book_id=? AND student_id=?",
            (book_id, student_id)
        )
        record = cursor.fetchone()

        if not record:
            messagebox.showerror("Error", "No such issued record found")
            conn.close()
            return

        conn.execute(
            "DELETE FROM book_issued WHERE book_id=? AND student_id=?",
            (book_id, student_id)
        )

        conn.execute(
            "UPDATE book_info SET copies = copies + 1 WHERE id=?",
            (book_id,)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Book Returned Successfully")
        self.show_all_records()

    # ================= SEARCH RECORD =================
    def search_record(self):
        keyword = self.book_id.get() or self.student_id.get()

        if not keyword:
            messagebox.showerror("Error", "Enter Book ID or Student ID to search")
            return

        conn = get_connection()
        cursor = conn.execute(
            "SELECT * FROM book_issued WHERE book_id=? OR student_id=?",
            (keyword, keyword)
        )
        records = cursor.fetchall()
        conn.close()

        self.tree.delete(*self.tree.get_children())

        if not records:
            messagebox.showinfo("Info", "No records found")
            return

        for row in records:
            self.tree.insert("", END, values=row)

    # ================= SHOW ALL =================
    def show_all_records(self):
        conn = get_connection()
        cursor = conn.execute("SELECT * FROM book_issued")
        records = cursor.fetchall()
        conn.close()

        self.tree.delete(*self.tree.get_children())

        for row in records:
            self.tree.insert("", END, values=row)

    def back_to_menu(self):
        self.root.destroy()
        from gui.menu import MenuWindow  # import here
        from tkinter import Tk
        new_root = Tk()
        MenuWindow(new_root)
        new_root.mainloop()