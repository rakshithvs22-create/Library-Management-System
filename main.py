from tkinter import Tk
from gui.login import LoginWindow
from database.db import initialize_database

if __name__ == "__main__":
    initialize_database()

    root = Tk()
    LoginWindow(root)
    root.mainloop()