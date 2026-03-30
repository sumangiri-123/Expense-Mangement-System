# 💰 Expense Management System

This project is a full-stack **Expense Management System** built using **Streamlit (frontend)** and **FastAPI (backend)**.
It allows users to manage and visualize their expenses efficiently.

---

## 📁 Project Structure

```
expense-management-system/
│
├── frontend/        # Streamlit UI
├── backend/         # FastAPI server
├── tests/           # Test cases
├── requirements.txt # Dependencies
└── README.md        # Documentation
```

---

## 🚀 Features

* Add, update, and delete expenses
* View expense data in tabular format
* Visualize expenses using charts
* FastAPI backend integration
* MySQL database support

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/sumangiri-123/Expense-Mangement-System.git
cd EXPENSE_TRACKING_SYSTEM
```

### 2. Install dependencies

```bash
pip install -r Requirements.txt
```

### 3. Run FastAPI server

```bash
uvicorn backend.server:app --reload
```

### 4. Run Streamlit app

```bash
streamlit run frontend/app.py
```

---

## 🗄️ Database Setup (MySQL)

1. Install MySQL Server
2. Create database:

```sql
CREATE DATABASE expense_manager;
```

3. Update your database credentials in the backend config

---

## 🧪 Run Tests

```bash
pytest
```

---

## 📌 Requirements

* Python 3.10+
* MySQL Server
* pip

---

## 👨‍💻 Author

**Suman Giri**
🔗 LinkedIn: https://www.linkedin.com/in/suman-giri-88960329b
🌐 Portfolio: https://sumangiri-123.github.io/Suman-Portfolio/

---
