from tkinter import *
from tkinter import messagebox
from database.db import get_connection
from gui.book import BookWindow
from gui.student import StudentWindow


class MenuWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Dashboard")
        self.root.geometry("600x450")
        self.root.resizable(False, False)

        Label(
            root,
            text="Library Management Dashboard",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        # ================= STATS FRAME =================
        stats_frame = Frame(root)
        stats_frame.pack(pady=10)

        self.total_books_label = Label(stats_frame, font=("Arial", 12))
        self.total_books_label.pack()

        self.issued_books_label = Label(stats_frame, font=("Arial", 12))
        self.issued_books_label.pack()

        self.available_books_label = Label(stats_frame, font=("Arial", 12))
        self.available_books_label.pack()

        # Load stats initially
        self.load_dashboard_stats()

        # ================= BUTTONS =================
        btn_frame = Frame(root)
        btn_frame.pack(pady=30)

        Button(btn_frame,
               text="📚 Book Management",
               width=25,
               command=self.open_books).pack(pady=5)

        Button(btn_frame,
               text="👨‍🎓 Student Activity",
               width=25,
               command=self.open_students).pack(pady=5)

        Button(btn_frame,
               text="🔄 Refresh Dashboard",
               width=25,
               command=self.load_dashboard_stats).pack(pady=5)

        Button(btn_frame,
               text="🚪 Logout",
               width=25,
               command=self.logout).pack(pady=5)

        Button(
            root,
            text="Back to Menu",
            width=15,
            command=self.back_to_menu
        ).place(x=750, y=20)

    # ================= DASHBOARD STATS =================
    def load_dashboard_stats(self):
        conn = get_connection()

        total_books = conn.execute(
            "SELECT COUNT(*) FROM book_info"
        ).fetchone()[0]

        issued_books = conn.execute(
            "SELECT COUNT(*) FROM book_issued"
        ).fetchone()[0]

        available_books = conn.execute(
            "SELECT SUM(copies) FROM book_info"
        ).fetchone()[0]

        conn.close()

        if available_books is None:
            available_books = 0

        self.total_books_label.config(
            text=f"Total Book Titles: {total_books}"
        )

        self.issued_books_label.config(
            text=f"Total Issued Books: {issued_books}"
        )

        self.available_books_label.config(
            text=f"Available Copies: {available_books}"
        )

    # ================= NAVIGATION =================
    def open_books(self):
        self.root.destroy()
        new_root = Tk()
        BookWindow(new_root)
        new_root.mainloop()

    def open_students(self):
        self.root.destroy()
        new_root = Tk()
        StudentWindow(new_root)
        new_root.mainloop()

    # ================= LOGOUT =================
    def logout(self):
        confirm = messagebox.askyesno("Confirm", "Do you want to logout?")
        if confirm:
            self.root.destroy()
            from tkinter import Tk
            from gui.login import LoginWindow
            new_root = Tk()
            LoginWindow(new_root)
            new_root.mainloop()

    def back_to_menu(self):
        self.root.destroy()
        new_root = Tk()
        MenuWindow(new_root)
        new_root.mainloop()