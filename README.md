# Employee-Information-System-Python-
A console-based Employee Information System developed in Python, featuring Admin Panel and Customer (Employee) Panel with file-based data storage.
This project demonstrates CRUD operations, authentication, recycle bin recovery, and role-based access.

# Project Overview-
The Employee Information System is designed to manage employee records efficiently.
It allows administrators to add, view, modify, delete, and recover employee records, while employees can log in and view only their own details.

# Features-
🔐 Authentication

- Admin Login

- Employee (Customer) Login

- Role-based access control

# 👨‍💼 Admin Panel Features

- Add Employee (Auto-generated Employee ID)

- Show All Employees

- Search Employee by ID

- Modify Employee Details:
      
      Name
  
      Department
  
      City
  
      Salary
  
      All Records

- Delete Employee:

      Single / All
  
      Temporary (Recycle Bin)
  
      Permanent

- View Recycle Bin

- Recover Recycle Bin:

      Single Record
      All Records

- Salary Report

- Total Employee Count

- Logout

# 👤 Employee (Customer) Panel Features

-Login using Username & Password

- View only their own details

- Secure access (cannot see other employees' data)

- Logout

# 🗂️ File Structure
Employee-Information-System/


├── project.py                           # Main Python source code

├── employee.xls                         # Active employee records

├── recycle.bin                          # Temporarily deleted records

├── autoID.xls                           # Auto-generated employee IDs

├── README.md                            # Project documentation

# 🛠️ Technologies Used

- Language: Python 3

Modules:

- os – file handling

- msvcrt – keyboard input (Windows)

- Storage: File-based (.xls as text files)

# ▶️ How to Run the Project

      - Prerequisites
      
      - Python 3.x
      
      - Windows OS (uses msvcrt)

- Steps:
      
      - git clone https://github.com/shailesh20032006/Employee-Information-System.git

      - cd Employee-Information-System

      - python project.py

# 🎓 Academic Use
This project demonstrates:

- File handling in Python

- Menu-driven programming

- Data validation

- Modular programming

- Real-world HR management logic

# 👤 Author

Shailesh Sharma

Python Developer

Student | Computer Applications
