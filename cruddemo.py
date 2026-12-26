import pyodbc
from contextlib import closing
from decimal import Decimal, InvalidOperation


# Database connection
def get_connection():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=EmployeeDB;"
        "user id=human1;"
        "password=GitHub@9871;"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
    )


# CREATE - Insert employee
def add_employee():
    name, department, salary = get_employee_details()

    with closing(get_connection()) as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO Employees (Name, Department, Salary)
            VALUES (?, ?, ?)
            """,
            (name, department, salary)
        )

        conn.commit()
        print("Employee added successfully!")


# READ - Display all employees
def view_employees():
    with closing(get_connection()) as conn:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM Employees ORDER BY EmployeeID"
        )

        employees = cursor.fetchall()

        if not employees:
            print("No employees found.")
            return

        print("\n===== EMPLOYEE DETAILS =====")

        print(f"{'ID':<6}{'Name':<25}{'Department':<20}{'Salary':>12}")
        print("-" * 63)

        for emp in employees:
            print(
                f"{emp.EmployeeID:<6}"
                f"{emp.Name:<25}"
                f"{emp.Department:<20}"
                f"{emp.Salary:>12.2f}"
            )


# READ - Search employee by ID
def search_employee():
    employee_id = int(input("Enter employee ID: "))

    with closing(get_connection()) as conn:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM Employees WHERE EmployeeID = ?",
            (employee_id,)
        )

        emp = cursor.fetchone()

        if emp:
            print("\nEmployee ID:", emp.EmployeeID)
            print("Name:", emp.Name)
            print("Department:", emp.Department)
            print("Salary:", emp.Salary)
        else:
            print("Employee not found.")


# UPDATE - Modify employee
def update_employee():
    employee_id = int(input("Enter employee ID: "))
    name, department, salary = get_employee_details()

    with closing(get_connection()) as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE Employees
            SET Name = ?, Department = ?, Salary = ?
            WHERE EmployeeID = ?
            """,
            (name, department, salary, employee_id)
        )

        affected_rows = cursor.rowcount
        conn.commit()

        if affected_rows > 0:
            print("Employee updated successfully!")
        else:
            print("Employee not found.")


# DELETE - Remove employee
def delete_employee():
    employee_id = int(input("Enter employee ID: "))

    confirm = input("Confirm deletion (y/n): ")

    if confirm.lower() != "y":
        print("Deletion cancelled.")
        return

    with closing(get_connection()) as conn:
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM Employees WHERE EmployeeID = ?",
            (employee_id,)
        )

        affected_rows = cursor.rowcount
        conn.commit()

        if affected_rows > 0:
            print("Employee deleted successfully!")
        else:
            print("Employee not found.")


# Accept and validate employee details
def get_employee_details():
    name = input("Enter employee name: ").strip()
    department = input("Enter department: ").strip()
    salary = Decimal(input("Enter salary: "))

    if not name or not department:
        raise ValueError("Name and department are required.")

    if not salary.is_finite() or salary < 0:
        raise ValueError("Enter a valid non-negative salary.")

    return name, department, salary


# Display menu
def display_menu():
    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")


# Main function
def main():

    # Test database connection
    try:
        with closing(get_connection()):
            print("Connected to SQL Server successfully!")

    except pyodbc.Error as e:
        print("Database connection failed:", e)
        return

    while True:
        display_menu()

        choice = input("Enter your choice (1-6): ")

        try:
            if choice == "1":
                add_employee()

            elif choice == "2":
                view_employees()

            elif choice == "3":
                search_employee()

            elif choice == "4":
                update_employee()

            elif choice == "5":
                delete_employee()

            elif choice == "6":
                print("Thank you for using the application!")
                break

            else:
                print("Invalid choice. Please try again.")

        except (ValueError, InvalidOperation) as e:
            print("Invalid input:", e)

        except pyodbc.Error as e:
            print("Database error:", e)


# Program entry point
if __name__ == "__main__":
    main()