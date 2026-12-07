<div align="center">

# 🎓 SRMS

### Student Record Management System

A clean, menu-driven console application built with **Python** and **MySQL (XAMPP)**.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-XAMPP-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

</div>

---

## 📖 About

**SRMS** lets you manage student records from the terminal. You can add, view, search, update and delete student data, and the program automatically calculates **total, percentage and grade** from the marks. Everything is stored in a MySQL database.

## ✨ Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | ➕ **Add Data** | Enter name, roll no and 3 subject marks |
| 2 | 📋 **Show All Data** | View every student in a formatted table |
| 3 | 🔍 **Search** | Find a student by roll no |
| 4 | 🗑️ **Delete** | Remove a student by roll no |
| 5 | ✏️ **Update** | Choose what to change: name, roll no or any marks |
| 6 | 🚪 **Exit** | Close the program safely |

**Smart update:** pressing Enter without choosing anything leaves the data unchanged. If you change marks, Total, Percentage and Grade are recalculated automatically.

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white) | Main programming language |
| ![MySQL](https://img.shields.io/badge/-MySQL-4479A1?logo=mysql&logoColor=white) | Database to store records |
| ![XAMPP](https://img.shields.io/badge/-XAMPP-FB7A24?logo=xampp&logoColor=white) | Local server for MySQL and phpMyAdmin |
| `mysql-connector-python` | Connects Python to MySQL |
| `tabulate` | Prints data in neat tables |

## 🖥️ Preview

**Menu**

```text
1. ADD DATA
2. SHOW ALL DATA
3. SEARCH BY ROLLNO
4. DELETE BY ROLLNO
5. UPDATE BY ROLLNO
6. EXIT
Enter Your Choice:
```

**Show all data**

```text
+----+--------+---------+---------+---------+---------+-------+-------+------------+
| Id | Name   | Roll No | Marks 1 | Marks 2 | Marks 3 | Grade | Total | Percentage |
+====+========+=========+=========+=========+=========+=======+=======+============+
|  9 | aditya |       1 |      99 |      95 |      95 | A+    |   289 |         96 |
+----+--------+---------+---------+---------+---------+-------+-------+------------+
```

## 🔄 How It Works

```mermaid
flowchart TD
    A([Start]) --> B[Show Menu]
    B --> C{User Choice}
    C -->|1| D[Add Student]
    C -->|2| E[Show All]
    C -->|3| F[Search by Roll No]
    C -->|4| G[Delete by Roll No]
    C -->|5| H[Update by Roll No]
    C -->|6| I([Exit])
    D --> B
    E --> B
    F --> B
    G --> B
    H --> B
```

## 🗄️ Database Structure

**Database:** `project`  **Table:** `record`

| Column | Type | Description |
|--------|------|-------------|
| `ID` | int (Primary Key, Auto Increment) | Unique id |
| `NAME` | varchar(100) | Student name |
| `ROLLNO` | int | Roll number |
| `MARKS1` | int | Marks in subject 1 |
| `MARKS2` | int | Marks in subject 2 |
| `MARKS3` | int | Marks in subject 3 |
| `GRADE` | varchar(100) | Calculated grade |
| `TOTAL` | int | Sum of 3 marks |
| `PERCENTAGE` | int | Total divided by 3 |

## 🏆 Grading System

| Percentage | Grade |
|:----------:|:-----:|
| 90 and above | **A+** |
| 70 to 89 | **B** |
| 40 to 69 | **C** |
| Below 40 | **F** |

## 🚀 Getting Started

### Prerequisites
- [Python 3](https://www.python.org/downloads/)
- [XAMPP](https://www.apachefriends.org/)

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/adyxcore/SRMS.git
cd SRMS
```

**2. Start XAMPP**

Open XAMPP Control Panel and start **Apache** and **MySQL**.

**3. Set up the database**
1. Open `http://localhost/phpmyadmin`
2. Create a new database named `project`
3. Click the `project` database, then **Import**, choose `database.sql` and click **Go**

**4. Install the libraries**
```bash
pip install -r requirements.txt
```

**5. Run the program**
```bash
python main.py
```

> 💡 If your MySQL has a password, change it in the `mysql.connector.connect(...)` part of `main.py`. The default XAMPP setup uses user `root` with an empty password.

## 📁 Project Structure

```text
SRMS/
├── main.py            # Main program
├── database.sql       # Database and table structure
├── requirements.txt   # Python libraries needed
├── .gitignore         # Files Git should ignore
└── README.md          # Project documentation
```

## 🔮 Future Improvements

- [ ] Input validation for marks (0 to 100)
- [ ] Duplicate roll no check
- [ ] Export records to CSV
- [ ] Login system for admin
- [ ] GUI version using Tkinter

## 👨‍💻 Author

**Aditya**

[![GitHub](https://img.shields.io/bad