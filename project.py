import os
import msvcrt

def parseEmployeeLine(line):
    data = line.strip().split("\t")

    # OLD FORMAT (5 fields)
    if len(data) == 5:
        eid, ename, edept, ecity, esal = data
        uname = ""
        pwd = ""

    # NEW FORMAT (7 fields)
    elif len(data) == 7:
        eid, ename, edept, ecity, esal, uname, pwd = data

    else:
        return None

    return eid, ename, edept, ecity, esal, uname, pwd


def autoID():
    if os.path.exists("autoID.xls") == False:
        return 1001
    else:
        fp = open("autoID.xls", "r")
        m = 0
        for i in fp.readlines():
            id = int(i.split("\n")[0])
            if id > m:
                m = id
        fp.close()
        return m + 1
    
def adminLogin():
    os.system('cls')
    print("====== ADMIN LOGIN ======")

    uname = input("Admin Username: ")
    pwd = input("Admin Password: ")

    # Hardcoded admin credentials
    if uname == "shailesh" and pwd == "shailesh123":
        print("Login Successful")
        input("Press Enter to continue...")
        adminPanel()
    else:
        print("Invalid Admin Credentials")
        input("Press Enter to retry...")



def AddEmployee():
    os.system('cls')
    print("Add Employee Module")

    eid = autoID()
    print("Employee ID:", eid)

    ename = input("Enter Name: ")
    edept = input("Enter Dept: ")
    ecity = input("Enter City: ")
    esal = input("Enter Salary: ")
    uname = input("Create Username: ")
    pwd = input("Create Password: ")

    fp = open("employee.xls", "a+")
    s = f"{eid}\t{ename}\t{edept}\t{ecity}\t{esal}\t{uname}\t{pwd}\n"
    fp.write(s)
    fp.close()

    fp2 = open("autoID.xls", "a+")
    fp2.write(str(eid) + "\n")
    fp2.close()

    print("Employee Added Successfully")
  

def showEmployee():
    os.system('cls')
    print("Show Employee Module")

    if not os.path.exists("employee.xls"):
        print("No File Found")
        return

    fp = open("employee.xls", "r")
    print("-" * 100)
    print("%8s\t%15s\t%10s\t%10s\t%10s" %
          ("ID", "Name", "Dept", "City", "Salary"))
    print("-" * 100)

    for i in fp.readlines():
        data = i.strip().split("\t")

        if len(data) == 5:
            eid, ename, edept, ecity, esal = data
        elif len(data) == 7:
            eid, ename, edept, ecity, esal, uname, pwd = data
        else:
            continue

        print("%8s\t%15s\t%10s\t%10s\t%10s" %
              (eid, ename, edept, ecity, esal))

    fp.close()


def searchEmployee():
    os.system('cls')
    empid = input("Enter Employee ID to Search -- ")

    if not os.path.exists("employee.xls"):
        print("No File Found")
        return

    fp = open("employee.xls", "r")
    found = False

    for line in fp:
        emp = parseEmployeeLine(line)
        if emp is None:
            continue
        eid, ename, edept, ecity, esal, uname, pwd = emp
        if eid == empid:
            print("\nRecord Found\n")
            print("ID:", eid)
            print("Name:", ename)
            print("Dept:", edept)
            print("City:", ecity)
            print("Salary:", esal)
            found = True
            break

    fp.close()

    if not found:
        print("No Record Found")


def modifyEmployee():
    os.system('cls')
    print("===== MODIFY EMPLOYEE =====")

    if not os.path.exists("employee.xls"):
        print("No File Found")
        input("Press Enter...")
        return

    empid = input("Enter Employee ID to Modify: ")
    found = False

    fp = open("employee.xls", "r")
    fp1 = open("employee_tmp.xls", "w")

    for line in fp:
        data = parseEmployeeLine(line)
        if not data:
            continue

        eid, ename, edept, ecity, esal, uname, pwd = data

        if eid == empid:
            found = True

            print("\nCurrent Record:")
            print(f"ID:{eid}  Name:{ename}  Dept:{edept}  City:{ecity}  Salary:{esal}")

            new_name = ename
            new_dept = edept
            new_city = ecity
            new_sal  = esal

            print("\nWhat do you want to modify?")
            print("1. Name")
            print("2. Department")
            print("3. City")
            print("4. Salary")
            print("5. All Records")
            print("6. Exit")

            ch = msvcrt.getch().decode()

            if ch == '1':
                new_name = input("\nEnter New Name: ")
            elif ch == '2':
                new_dept = input("\nEnter New Department: ")
            elif ch == '3':
                new_city = input("\nEnter New City: ")
            elif ch == '4':
                new_sal = input("\nEnter New Salary: ")
            elif ch == '5':
                new_name = input("\nEnter New Name: ")
                new_dept = input("Enter New Department: ")
                new_city = input("Enter New City: ")
                new_sal  = input("Enter New Salary: ")
            elif ch == '6':
                fp1.write(line)
                continue

            print("\nAre you sure you want to modify this record? (y/n)")
            confirm = msvcrt.getch().decode().lower()

            if confirm == 'y':
                fp1.write(f"{eid}\t{new_name}\t{new_dept}\t{new_city}\t{new_sal}\t{uname}\t{pwd}\n")
                print("\nRecord Modified Successfully")
            else:
                fp1.write(line)
                print("\nModification Cancelled")

        else:
            fp1.write(line)

    fp.close()
    fp1.close()

    if not found:
        os.remove("employee_tmp.xls")
        print("\nEmployee ID Not Found")
    else:
        os.remove("employee.xls")
        os.rename("employee_tmp.xls", "employee.xls")

    input("\nPress Enter to continue...")



def deleteEmployee():
    os.system('cls')
    print("===== DELETE EMPLOYEE =====")
    print("1. Delete Single Employee")
    print("2. Delete All Employees")
    print("3. Exit")

    ch = msvcrt.getch().decode()

    # =============================
    # 1️⃣ DELETE SINGLE EMPLOYEE
    # =============================
    if ch == '1':
        empid = input("\nEnter Employee ID to Delete: ")
        print("\n1. Temporary Delete")
        print("2. Permanent Delete")

        dch = msvcrt.getch().decode()

        fp = open("employee.xls", "r")
        tmp = open("employee_tmp.xls", "w")
        found = False

        if dch == '1':
            rb = open("recycle.bin", "a")
        else:
            rb = None

        for line in fp:
            data = parseEmployeeLine(line)
            if not data:
                continue

            eid = data[0]

            if eid == empid:
                found = True
                if dch == '1':
                    rb.write(line)   # move to recycle bin
            else:
                tmp.write(line)

        fp.close()
        tmp.close()
        if rb:
            rb.close()

        if found:
            os.remove("employee.xls")
            os.rename("employee_tmp.xls", "employee.xls")
            print("\nEmployee deleted successfully")
        else:
            os.remove("employee_tmp.xls")
            print("\nEmployee ID not found")

    # =============================
    # 2️⃣ DELETE ALL EMPLOYEES
    # =============================
    elif ch == '2':
        print("\n1. Temporary Delete (Recycle Bin)")
        print("2. Permanent Delete")

        dch = msvcrt.getch().decode()

        if dch == '1':
            fp = open("employee.xls", "r")
            rb = open("recycle.bin", "a")

            for line in fp:
                rb.write(line)

            fp.close()
            rb.close()

        if os.path.exists("employee.xls"):
            os.remove("employee.xls")

        print("\nAll employee records deleted")

    # =============================
    # 3️⃣ EXIT
    # =============================
    else:
        return

    input("\nPress Enter to continue...")




def salaryReport():
    os.system('cls')
    total = 0
    count = 0

    if not os.path.exists("employee.xls"):
        print("No File Found")
        return

    fp = open("employee.xls", "r")
    for line in fp:
        emp = parseEmployeeLine(line)
        if emp:
            total += int(emp[4])
            count += 1

    fp.close()

    print("Total Salary:", total)
    print("Average Salary:", total // count if count else 0)


def totalEmployeeCount():
    if not os.path.exists("employee.xls"):
        print("Total Employees: 0")
        return

    fp = open("employee.xls", "r")
    count = sum(1 for line in fp if parseEmployeeLine(line))
    fp.close()

    print("Total Employees:", count)


def showRecycleEmployee():
    os.system('cls')
    print("===== RECYCLE BIN =====")

    if not os.path.exists("recycle.bin"):
        print("Recycle Bin Empty")
        input("Press Enter...")
        return

    fp = open("recycle.bin", "r")
    empty = True

    for line in fp:
        data = parseEmployeeLine(line)
        if data:
            empty = False
            eid, ename, edept, ecity, esal, _, _ = data
            print(f"{eid}\t{ename}\t{edept}\t{ecity}\t{esal}")

    fp.close()

    if empty:
        print("Recycle Bin Empty")

    input("\nPress Enter to continue...")


def recoverRecycleEmployee():
    os.system('cls')
    print("===== RECOVER RECYCLE EMPLOYEE =====")
    print("1. Recover Single Record")
    print("2. Recover All Records")
    print("3. Exit")

    ch = msvcrt.getch().decode()

    # 🔹 Recover single employee
    if ch == '1':
        empid = input("\nEnter Employee ID to Recover: ")
        found = False

        rb = open("recycle.bin", "r")
        rb1 = open("recycle_tmp.bin", "w")
        fp = open("employee.xls", "a")

        for line in rb:
            data = parseEmployeeLine(line)
            if not data:
                continue

            eid = data[0]

            if eid == empid:
                found = True
                fp.write(line)
                print("\nEmployee Restored Successfully")
            else:
                rb1.write(line)

        rb.close()
        rb1.close()
        fp.close()

        if not found:
            os.remove("recycle_tmp.bin")
            print("\nEmployee ID Not Found in Recycle Bin")
        else:
            os.remove("recycle.bin")
            os.rename("recycle_tmp.bin", "recycle.bin")

    # 🔹 Recover all employees
    elif ch == '2':
        if not os.path.exists("recycle.bin"):
            print("\nRecycle Bin Empty")
        else:
            rb = open("recycle.bin", "r")
            fp = open("employee.xls", "a")

            empty = True
            for line in rb:
                data = parseEmployeeLine(line)
                if data:
                    empty = False
                    fp.write(line)

            rb.close()
            fp.close()

            if empty:
                print("\nRecycle Bin Already Empty")
            else:
                os.remove("recycle.bin")
                print("\nAll Employees Restored Successfully")

    else:
        return

    input("\nPress Enter to continue...")


def adminPanel():
    while True:
        os.system('cls')
        print("========================================")
        print("            ADMIN PANEL")
        print("========================================")
        print("1. Add Employee")
        print("2. Show Employee")
        print("3. Search Employee")
        print("4. Modify Employee")
        print("5. Delete Report")
        print("6. Salary Report")
        print("7. Total Employee Count")
        print("8. Show Recycle Bin")
        print("9. Recover Recycle Bin")
        print("0.Logout")
        ch = msvcrt.getch().decode()

        if ch == '1':
            AddEmployee()
        elif ch == '2':
            showEmployee()
        elif ch == '3':
            searchEmployee()
        elif ch == '4':
            modifyEmployee()
        elif ch == '5':
            deleteEmployee()
        elif ch == '6':
            salaryReport()
        elif ch == '7':
            totalEmployeeCount()
        elif ch == '8':
            showRecycleEmployee()
        elif ch == '9':
            recoverRecycleEmployee()
        elif ch == '0':
            print("\nLogging out...")
            break
        input("\nPress Enter to continue...")

def customerlogin():
    os.system('cls')
    print("===== EMPLOYEE LOGIN =====")

    uname = input("Username: ")
    pwd = input("Password: ")

    fp = open("employee.xls", "r")
    for line in fp:
        data = parseEmployeeLine(line)
        if data:
            eid, ename, edept, ecity, esal, file_uname, file_pwd = data
            if uname == file_uname and pwd == file_pwd:
                fp.close()
                customerPanel(eid)   # ✅ pass eid AFTER login
                return

    fp.close()
    print("Invalid Username or Password")
    input("Press Enter to continue...")

def customerPanel(eid):
    while True:
        os.system('cls')
        print("===== EMPLOYEE PANEL =====")

        fp = open("employee.xls", "r")
        for line in fp:
            data = parseEmployeeLine(line)
            if data:
                feid, ename, edept, ecity, esal, _, _ = data
                if feid == eid:
                    print(f"""Employee ID : {feid}Name        : {ename}Department  : {edept}City        : {ecity}Salary      : {esal}""")
                    break
        fp.close()

        print("1. Logout")
        ch = msvcrt.getch().decode()
        if ch == '1':
            break



def MainMenu():
    while True:
        os.system('cls')
        print("===== EMPLOYEE INFORMATION SYSTEM =====")
        print("1. Admin Login")
        print("2. Employee Login")
        print("3. Exit")

        ch = msvcrt.getch().decode()

        if ch == '1':
            adminLogin()
        elif ch == '2':
            customerlogin()
        elif ch == '3':
            break



MainMenu()

