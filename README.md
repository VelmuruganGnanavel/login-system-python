# login-system-python
A Python-based CLI Login and Registration System that allows users to register and authenticate using credentials stored in a local file. Demonstrates file handling and basic authentication logic.
# 🔐 Login & Registration System (CLI - Python)

## 📌 Overview

This is a simple command-line based Login and Registration system built using Python.
It allows users to register with a username and password, and later log in using saved credentials.

User data is stored locally in a text file, making it a beginner-friendly project to understand file handling and authentication basics.

---

## ✨ Features

* 👤 User Registration
* 🔑 User Login Authentication
* 📂 Data stored in file (`register.txt`)
* ❌ Handles incorrect login attempts
* 🔁 Menu-driven CLI interface

---

## 🛠️ Tech Stack

* Python 3
* File Handling
* Basic Authentication Logic

---

## 📁 Project Structure

```
login-system/
│── login.py
│── register.txt
│── README.md
```

---

## ▶️ How to Run

### 1. Clone Repository

```
git clone https://github.com/your-username/login-system-python.git
```

### 2. Navigate to Folder

```
cd login-system-python
```

### 3. Run Program

```
python login.py
```

---

## 🧠 How It Works

* Users can register with a username and password
* Credentials are stored in a text file
* During login, input is compared with stored data
* If matched → Login successful
* Else → Error message

---

## 🖥️ Sample Menu

```
Welcome to Login System
1. Login
2. Register
3. Exit
```

---

## 📚 Learning Outcomes

* Understanding file handling in Python
* Working with user input
* Building authentication logic
* Creating CLI-based applications

---

## ⚠️ Limitations

* Passwords are stored in plain text (not secure)
* No encryption or hashing
* No GUI

---

## 🔮 Future Improvements

* Add password hashing (security)
* Build GUI using Tkinter
* Use database (SQLite/MySQL)
* Add password validation

---

## 👨‍💻 Author

Velmurugan G

