# ☁ Cloud Code Execution Engine

A cloud-based code execution engine that allows users to write, compile, and execute programs directly from a web browser without installing any local compiler or interpreter.

This project simulates the working of online IDEs such as Replit, HackerRank, and CodeChef.

---

## 🚀 Features

- 🌐 Cloud-style server-side code execution
- 🐍 Python code execution
- 💻 C++ code compilation and execution
- ☕ Java compilation and execution
- 🎨 Multiple UI themes (Default & Hacker Theme)
- ⌨️ Keyboard shortcut (Ctrl + Enter to run code)
- 🧮 Line numbers like VS Code
- 🔒 Basic security checks for unsafe code
- ⚡ Fast execution with timeout control
- 🧩 IDE-like user interface

---

## 🏗 Project Architecture


User Browser
↓
Web Interface (HTML, CSS, JavaScript)
↓
Flask Backend (API)
↓
Security Check
↓
Code Execution Engine (subprocess)
↓
Output / Error
↓
User Browser


---

## 🛠 Technologies Used

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask Framework

### Execution Tools
- Python Interpreter
- g++ Compiler (C++)
- javac & JVM (Java)

---

## 📦 Python Libraries Used

| Library     | Type        | Purpose |
|------------|------------|---------|
| Flask      | External   | Web framework |
| subprocess | Built-in  | Code execution |
| tempfile   | Built-in  | Temporary file handling |
| os         | Built-in  | File operations |

---

## 📁 Project Structure




---

## ▶️ How to Run the Project

### 1️⃣ Clone or Download the Project
```bash
git clone <repository-url>
cd cloud_code_execution_engine


2️⃣ Create Virtual Environment
python -m venv venv

3️⃣ Activate Virtual Environment

4️⃣ Install Dependencies
pip install -r requirements.txt

5️⃣ Run the Application
python app.py