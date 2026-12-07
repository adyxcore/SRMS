<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b0f1a,45:6a11cb,100:00e5ff&height=260&section=header&text=SRMS&fontSize=90&fontColor=eafcff&animation=fadeIn&fontAlignY=38&desc=Student%20Record%20Management%20System&descAlignY=60&descSize=22&descColor=b8f7ff" width="100%" />

<a href="#">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=00E5FF&center=true&vCenter=true&width=700&lines=%24+python+main.py;%E2%9E%95+ADD+a+student+in+seconds;%F0%9F%93%8B+SHOW+every+record+in+a+neat+table;%F0%9F%94%8D+SEARCH+by+roll+number;%E2%9C%8F%EF%B8%8F+UPDATE+and+auto-regrade;%F0%9F%8F%86+Total+%E2%86%92+Percentage+%E2%86%92+Grade%2C+instantly" alt="typing animation" />
</a>

<br/><br/>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-XAMPP-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Terminal-00E5FF?style=for-the-badge&labelColor=0b0f1a)
![Status](https://img.shields.io/badge/Status-Completed-39FF14?style=for-the-badge&labelColor=0b0f1a)
![License](https://img.shields.io/badge/License-MIT-FF2E97?style=for-the-badge&labelColor=0b0f1a)

**[✨ Features](#-what-srms-does)** &nbsp;•&nbsp; **[🔄 Flow](#-the-program-loop)** &nbsp;•&nbsp; **[🏆 Grades](#-the-grade-engine)** &nbsp;•&nbsp; **[🗄️ Database](#️-the-vault)** &nbsp;•&nbsp; **[🚀 Run It](#-boot-sequence)** &nbsp;•&nbsp; **[🔮 Roadmap](#-roadmap)**

</div>

<br/>

## 🌱 The Idea

> Student marks live in registers, spreadsheets and scraps of paper, and someone always has to add them up by hand.

**SRMS** moves the register into a **MySQL database** and puts it behind a clean, menu-driven **terminal interface**. You type a few numbers, and it does the sums: **total, percentage and grade**, every time, without a calculator.

<br/>

```text
┌──────────────────────────────────────────────────────────┐
│  ● ● ●                  srms@terminal                    │
├──────────────────────────────────────────────────────────┤
│  $ python main.py                                        │
│                                                          │
│  [ OK ] connecting to MySQL ............ project         │
│  [ OK ] loading table .................. record          │
│  [ OK ] grade engine ................... armed           │
│                                                          │
│  1. ADD DATA                                             │
│  2. SHOW ALL DATA                                        │
│  3. SEARCH BY ROLLNO                                     │
│  4. DELETE BY ROLLNO                                     │
│  5. UPDATE BY ROLLNO                                     │
│  6. EXIT                                                 │
│                                                          │
│  Enter Your Choice: █                                    │
└──────────────────────────────────────────────────────────┘
```

<br/>

## ✨ What SRMS Does

<table>
<tr>
<td width="50%" valign="top">

### ➕ Add Data
Enter a **name**, a **roll number** and **3 subject marks**. Total, percentage and grade are computed on save.

</td>
<td width="50%" valign="top">

### 📋 Show All Data
Every student printed in one **formatted table**, powered by `tabulate`.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🔍 Search by Roll No
Pull up one student instantly, no scrolling through the whole list.

</td>
<td width="50%" valign="top">

### 🗑️ Delete by Roll No
Remove a student record cleanly with just their roll number.

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### ✏️ Smart Update
Choose exactly what to change: **name**, **roll number** or **any of the marks**. Press Enter without choosing and **nothing changes**. If marks change, **Total, Percentage and Grade are recalculated automatically**.

</td>
</tr>
</table>

<br/>

## 🔄 The Program Loop

```mermaid
flowchart TD
    A(["⚡ Start"]) --> B["📟 Show Menu"]
    B --> C{"🎯 User Choice"}
    C -->|1| D["➕ Add Student"]
    C -->|2| E["📋 Show All"]
    C -->|3| F["🔍 Search by Roll No"]
    C -->|4| G["🗑️ Delete by Roll No"]
    C -->|5| H["✏️ Update by Roll No"]
    C -->|6| I(["🚪 Exit"])
    D --> B
    E --> B
    F --> B
    G --> B
    H --> B

    style A fill:#0b0f1a,color:#eafcff,stroke:#00e5ff
    style B fill:#1b1340,color:#eafcff,stroke:#00e5ff
    style C fill:#6a11cb,color:#ffffff,stroke:#00e5ff
    style D fill:#1b1340,color:#eafcff,stroke:#39ff14
    style E fill:#1b1340,color:#eafcff,stroke:#39ff14
    style F fill:#1b1340,color:#eafcff,stroke:#39ff14
    style G fill:#1b1340,color:#eafcff,stroke:#ff2e97
    style H fill:#1b1340,color:#eafcff,stroke:#39ff14
    style I fill:#00e5ff,color:#0b0f1a,stroke:#0b0f1a
```

<br/>

## 🏆 The Grade Engine

Marks go in, a grade comes out:

```mermaid
flowchart LR
    M["📝 3 Marks"] --> T["➕ Total"]
    T --> P["➗ Percentage<br/>(Total ÷ 3)"]
    P --> G{"🏅 Grade"}
    G -->|"90 and above"| A["A+"]
    G -->|"70 to 89"| B["B"]
    G -->|"40 to 69"| C["C"]
    G -->|"Below 40"| F["F"]

    style M fill:#1b1340,color:#eafcff,stroke:#00e5ff
    style T fill:#1b1340,color:#eafcff,stroke:#00e5ff
    style P fill:#1b1340,color:#eafcff,stroke:#00e5ff
    style G fill:#6a11cb,color:#ffffff,stroke:#00e5ff
    style A fill:#39ff14,color:#0b0f1a,stroke:#0b0f1a
    style B fill:#00e5ff,color:#0b0f1a,stroke:#0b0f1a
    style C fill:#ffc857,color:#0b0f1a,stroke:#0b0f1a
    style F fill:#ff2e97,color:#ffffff,stroke:#0b0f1a
```

| Percentage | Grade |
|:----------:|:-----:|
| 90 and above | 🥇 **A+** |
| 70 to 89 | 🥈 **B** |
| 40 to 69 | 🥉 **C** |
| Below 40 | 📕 **F** |

<br/>

## 🖥️ Live Output

```text
+----+--------+---------+---------+---------+---------+-------+-------+------------+
| Id | Name   | Roll No | Marks 1 | Marks 2 | Marks 3 | Grade | Total | Percentage |
+====+========+=========+=========+=========+=========+=======+=======+============+
|  9 | aditya |       1 |      99 |      95 |      95 | A+    |   289 |         96 |
+----+--------+---------+---------+---------+---------+-------+-------+------------+
```

<br/>

## 🗄️ The Vault

**Database:** `project`  ·  **Table:** `record`

```mermaid
erDiagram
    RECORD {
        int ID PK "auto increment"
        varchar NAME "100"
        int ROLLNO
        int MARKS1
        int MARKS2
        int MARKS3
        varchar GRADE "100, calculated"
        int TOTAL "sum of 3 marks"
        int PERCENTAGE "total / 3"
    }
```

| Column | Type | Description |
|--------|------|-------------|
| `ID` | int, primary key, auto increment | Unique id |
| `NAME` | varchar(100) | Student name |
| `ROLLNO` | int | Roll number |
| `MARKS1` | int | Marks in subject 1 |
| `MARKS2` | int | Marks in subject 2 |
| `MARKS3` | int | Marks in subject 3 |
| `GRADE` | varchar(100) | Calculated grade |
| `TOTAL` | int | Sum of 3 marks |
| `PERCENTAGE` | int | Total divided by 3 |

<br/>

## 🛠️ Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/-MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![XAMPP](https://img.shields.io/badge/-XAMPP-FB7A24?style=flat-square&logo=xampp&logoColor=white)
![phpMyAdmin](https://img.shields.io/badge/-phpMyAdmin-6C78AF?style=flat-square&logo=phpmyadmin&logoColor=white)

</div>

| Layer | Choice |
|-------|--------|
| **Language** | Python 3 |
| **Database** | MySQL, run locally through XAMPP |
| **DB admin** | phpMyAdmin (import the schema, inspect rows) |
| **Connector** | `mysql-connector-python` |
| **Output** | `tabulate` for clean tables |

<br/>

## 🚀 Boot Sequence

**Prerequisites:** [Python 3](https://www.python.org/downloads/) and [XAMPP](https://www.apachefriends.org/)

```bash
# 1. Clone the repository
git clone https://github.com/adyxcore/SRMS.git
cd SRMS
```

**2. Power up XAMPP:** open the Control Panel and start **Apache** and **MySQL**.

**3. Load the database**
1. Open `http://localhost/phpmyadmin`
2. Create a database named `project`
3. Select it, click **Import**, choose `database.sql`, then **Go**

```bash
# 4. Install the libraries
pip install -r requirements.txt

# 5. Launch
python main.py
```

<details>
<summary><b>🔐 My MySQL has a password</b></summary>

<br/>

Edit the `mysql.connector.connect(...)` call in `main.py` and add your password. A default XAMPP setup uses user `root` with an **empty password**.

</details>

<br/>

## 📁 Project Structure

```text
SRMS/
├── main.py            # main program
├── database.sql       # database and table structure
├── requirements.txt   # Python libraries needed
├── .gitignore         # files Git should ignore
└── README.md          # project documentation
```

<br/>

## 🔮 Roadmap

- [ ] Input validation for marks (0 to 100)
- [ ] Duplicate roll number check
- [ ] Export records to CSV
- [ ] Admin login system
- [ ] GUI version using Tkinter

<br/>

## 👨‍💻 Author

<div align="center">

### 🧑‍🚀 Aditya

[![GitHub](https://img.shields.io/badge/GitHub-adyxcore-181717?style=for-the-badge&logo=github)](https://github.com/adyxcore)

<br/>

### ⭐ If SRMS helped you, drop a star! ⭐

*Built with Python, MySQL and a lot of terminal time.*

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00e5ff,55:6a11cb,100:0b0f1a&height=110&section=footer" width="100%" />

</div>
