<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:fdf6e3,100:f3e3b5&height=14&section=header" width="100%" />

<img src="https://readme-typing-svg.demolab.com?font=Courier+Prime&weight=700&size=14&pause=1200&color=B3261E&center=true&vCenter=true&width=620&lines=OFFICIAL+REPORT+CARD+%E2%80%94+ACADEMIC+SESSION+2025%E2%80%9326;ISSUED+BY+THE+TERMINAL+REGISTRAR%E2%80%99S+OFFICE;CONFIDENTIAL%3A+DO+NOT+FOLD%2C+STAPLE+OR+SPINDLE" alt="report card header" />

# 🎓 S · R · M · S
### Student Record Management System
*The registrar's office, rebuilt as a terminal.*

<br/>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-XAMPP-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Result](https://img.shields.io/badge/Result-PASS-2ea44f?style=for-the-badge&labelColor=1a1a1a)
![Grade](https://img.shields.io/badge/Final%20Grade-A%2B-B3261E?style=for-the-badge&labelColor=1a1a1a)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

</div>

<br/>

```text
╔══════════════════════════════════════════════════════════════════════╗
║                      T E R M I N A L   U N I V E R S I T Y           ║
║                          R E P O R T   C A R D                       ║
╠══════════════════════════════════════════════════════════════════════╣
║  Student      :  SRMS (Student Record Management System)             ║
║  Class        :  Console Applications, Section P                     ║
║  Teacher      :  Python 3          Lab : MySQL @ XAMPP               ║
╠═══════════════════════════════╦══════════╦═══════════════════════════╣
║  SUBJECT                      ║  MARKS   ║  REMARKS                  ║
╠═══════════════════════════════╬══════════╬═══════════════════════════╣
║  Add records                  ║  100/100 ║  Neat handwriting.        ║
║  View records                 ║  100/100 ║  Tables are aligned.      ║
║  Search & delete              ║   95/100 ║  Quick to find anyone.    ║
║  Update records               ║   99/100 ║  Recalculates by itself.  ║
║  Input validation             ║   40/100 ║  See "Teacher's Remarks". ║
╠═══════════════════════════════╩══════════╩═══════════════════════════╣
║  RESULT : PASS               GRADE : A+              STATUS : OPEN   ║
╚══════════════════════════════════════════════════════════════════════╝
```

<br/>

## 📓 Admission Notes

Every school has the same problem: a register full of names, marks and crossed-out corrections.

**SRMS** is that register, moved into a MySQL database and driven from the terminal. You add, view, search, update and delete student records, and it does the arithmetic the old register never did: **total, percentage and grade** are worked out from the marks, every time.

<br/>

## 📚 The Syllabus

| Period | Subject | What happens |
|:-:|:--|:--|
| **1** | ➕ **Admissions** | Enter a name, a roll number and 3 subject marks. |
| **2** | 📋 **Roll Call** | Every student, printed in one tidy table. |
| **3** | 🔍 **Find a Student** | Look anyone up by roll number. |
| **4** | 🗑️ **Struck Off** | Remove a student by roll number. |
| **5** | ✏️ **Corrections** | Change the name, roll number or any marks. |
| **6** | 🚪 **Home Time** | Close the program safely. |

> ✏️ **Smart corrections.** Press Enter without choosing anything and nothing changes. Change a mark and the Total, Percentage and Grade are rewritten for you.

<br/>

## 🏅 Grading Scale

```text
   90 ─────────────────────────────────────────── 100   →   A+   🥇
   70 ──────────────────────────────── 89                →   B    🥈
   40 ──────────────────── 69                            →   C    🥉
    0 ──────── 39                                        →   F    📕
```

<br/>

## 🖥️ A Day in the Terminal

**Morning assembly (the menu)**

```text
┌──────────────────────────────┐
│  1. ADD DATA                 │
│  2. SHOW ALL DATA            │
│  3. SEARCH BY ROLLNO         │
│  4. DELETE BY ROLLNO         │
│  5. UPDATE BY ROLLNO         │
│  6. EXIT                     │
└──────────────────────────────┘
Enter Your Choice:
```

**Roll call (option 2)**

```text
+----+--------+---------+---------+---------+---------+-------+-------+------------+
| Id | Name   | Roll No | Marks 1 | Marks 2 | Marks 3 | Grade | Total | Percentage |
+====+========+=========+=========+=========+=========+=======+=======+============+
|  9 | aditya |       1 |      99 |      95 |      95 | A+    |   289 |         96 |
+----+--------+---------+---------+---------+---------+-------+-------+------------+
```

<br/>

## 🔔 How the School Day Runs

```mermaid
flowchart TD
    A([🔔 Bell rings]) --> B[Show Menu]
    B --> C{Pick a period}
    C -->|1| D[Add Student]
    C -->|2| E[Show All]
    C -->|3| F[Search by Roll No]
    C -->|4| G[Delete by Roll No]
    C -->|5| H[Update by Roll No]
    C -->|6| I([🏠 Home time])
    D --> B
    E --> B
    F --> B
    G --> B
    H --> B

    style A fill:#fdf6e3,stroke:#B3261E,color:#1a1a1a
    style I fill:#B3261E,stroke:#1a1a1a,color:#fff
```

<br/>

## 🗄️ The Registrar's Ledger

**Database:** `project`  ·  **Table:** `record`

| Column | Type | Note |
|:--|:--|:--|
| `ID` | int, primary key, auto increment | Unique admission number |
| `NAME` | varchar(100) | Student name |
| `ROLLNO` | int | Roll number |
| `MARKS1` | int | Subject 1 |
| `MARKS2` | int | Subject 2 |
| `MARKS3` | int | Subject 3 |
| `GRADE` | varchar(100) | Worked out for you |
| `TOTAL` | int | Sum of the 3 marks |
| `PERCENTAGE` | int | Total divided by 3 |

<br/>

## 🧰 Stationery

| Item | Used for |
|:--|:--|
| ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white) | The teacher: all the logic |
| ![MySQL](https://img.shields.io/badge/-MySQL-4479A1?logo=mysql&logoColor=white) | The register: where records live |
| ![XAMPP](https://img.shields.io/badge/-XAMPP-FB7A24?logo=xampp&logoColor=white) | The school building: local server and phpMyAdmin |
| `mysql-connector-python` | Carries messages between Python and MySQL |
| `tabulate` | Draws the neat tables |

<br/>

## 🎒 Enrol Yourself

**You need:** [Python 3](https://www.python.org/downloads/) and [XAMPP](https://www.apachefriends.org/)

**1. Collect the forms**
```bash
git clone https://github.com/adyxcore/SRMS.git
cd SRMS
```

**2. Open the school gates**

Start **Apache** and **MySQL** in the XAMPP Control Panel.

**3. Prepare the register**
1. Open `http://localhost/phpmyadmin`
2. Create a database named `project`
3. Select it, click **Import**, choose `database.sql`, then **Go**

**4. Buy the stationery**
```bash
pip install -r requirements.txt
```

**5. Ring the bell**
```bash
python main.py
```

> 💡 If your MySQL has a password, edit the `mysql.connector.connect(...)` call in `main.py`. A default XAMPP setup uses user `root` with an empty password.

<br/>

## 🗂️ Locker Contents

```text
SRMS/
├── main.py            # the whole school, in one file
├── database.sql       # the register's blank pages
├── requirements.txt   # stationery list
├── .gitignore         # things Git should not carry home
└── README.md          # this report card
```

<br/>

## 🖋️ Teacher's Remarks

<table>
<tr>
<td>

*"Works well and the output is a pleasure to read. **Could do better** in the areas circled in red below."*

- [ ] Marks should be limited to **0 to 100**
- [ ] Catch **duplicate roll numbers**
- [ ] **Export** records to CSV
- [ ] **Admin login** before anyone touches the register
- [ ] A **Tkinter GUI** edition

<div align="right"><sub>— Python 3, Class Teacher</sub></div>

</td>
</tr>
</table>

<br/>

## ✍️ Signed

<div align="center">

```text
 ┌──────────────────────────────────────────┐
 │                                          │
 │   Issued by   ~ Aditya ~                 │
 │               github.com/adyxcore        │
 │                                          │
 │   Principal's seal :  ( A+ )             │
 │                                          │
 └──────────────────────────────────────────┘
```

[![GitHub](https://img.shields.io/badge/GitHub-adyxcore-181717?style=for-the-badge&logo=github)](https://github.com/adyxcore)

*Pass marks are 40. This project aimed higher.* ⭐

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:f3e3b5,100:fdf6e3&height=14&section=footer" width="100%" />

</div>
