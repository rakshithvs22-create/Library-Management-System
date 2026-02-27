from tkinter import *
from tkinter import messagebox
from database.db import get_connection
from gui.menu import MenuWindow


class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management - Login")
        self.root.geometry("450x350")
        self.root.resizable(False, False)

        # ================= HEADER =================
        Label(
            root,
            text="Library Management System",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        Label(
            root,
            text="Admin Login",
            font=("Arial", 12)
        ).pack(pady=5)

        # ================= LOGIN FRAME =================
        frame = Frame(root)
        frame.pack(pady=20)

        Label(frame, text="Username").grid(row=0, column=0, pady=10, sticky=W)
        self.username = Entry(frame, width=25)
        self.username.grid(row=0, column=1, pady=10)

        Label(frame, text="Password").grid(row=1, column=0, pady=10, sticky=W)
        self.password = Entry(frame, show="*", width=25)
        self.password.grid(row=1, column=1, pady=10)

        # ================= BUTTONS =================
        Button(
            root,
            text="Login",
            width=20,
            command=self.login
        ).pack(pady=10)

        Button(
            root,
            text="Clear",
            width=20,
            command=self.clear_fields
        ).pack(pady=5)

        # ================= ENTER KEY BIND =================
        self.root.bind("<Return>", lambda event: self.login())

    # ================= LOGIN FUNCTION =================
    def login(self):
        username = self.username.get().strip()
        password = self.password.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "All fields are required")
            return

        conn = get_connection()
        cursor = conn.execute(
            "SELECT * FROM login WHERE username=? AND password=?",
            (username, password)
        )
        user = cursor.fetchone()
        conn.close()

        if user:
            messagebox.showinfo("Success", "Login Successful")

            # Close login window
            self.root.destroy()

            # Open Menu window
            new_root = Tk()
            MenuWindow(new_root)
            new_root.mainloop()
        else:
            messagebox.showerror("Error", "Invalid username or password")
            self.clear_fields()

    # ================= CLEAR FUNCTION =================
    def clear_fields(self):
        self.username.delete(0, END)
        self.password.delete(0, END)
        self.username.focus()