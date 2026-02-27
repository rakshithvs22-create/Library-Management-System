# 📚 Library Management System (Tkinter + SQLite)

A structured desktop-based Library Management System built using **Python (Tkinter)** and **SQLite**, designed with modular architecture and single database configuration.

---

## 🚀 Features

### 🔐 Authentication
- Admin Login
- Single database for user authentication
- Logout functionality

### 📚 Book Management
- Add new books
- Search books (ID / Title / Author / Genre)
- Show all books
- Update book copies (Add/Delete)
- Delete book (only if not issued)
- Treeview table display

### 👨‍🎓 Student Activity
- Issue book
- Return book
- Prevent duplicate issue
- Prevent issuing when no copies available
- Search issued records
- View all issued records
- Treeview display

### 📊 Dashboard
- Navigation between pages
- Clean structured UI
- Back & Logout options

---

## 🏗 Project Structure

LibraryManagementSystem/
│
├── main.py
│
├── database/
│ └── db.py # Single DB connection & initialization
│
├── gui/
│ ├── login.py # Login Page
│ ├── menu.py # Dashboard Page
│ ├── book.py # Book Management
│ └── student.py # Student Activity
│
└── library.db # SQLite Database (auto created)