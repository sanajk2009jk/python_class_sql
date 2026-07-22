from clinic_db import Clinic

def main():
    c = Clinic()
    while True:
        print("\n=== MAIN CLINIC MENU ===")
        print("1. Manage Patients")
        print("2. Manage Doctors")
        print("3. Manage Appointments")
        print("4. Manage Invoices")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            print("\n-- Patient Management --")
            print("1. Add | 2. Delete | 3. Update | 4. Search | 5. Show All")
            sub = input("Select: ")
            if sub == '1':
                c.insert_patient(input("Name: "), input("Family: "), input("Phone: "))
            elif sub == '2':
                c.delete_patient(int(input("P-Code to delete: ")))
            elif sub == '3':
                c.update_patient(int(input("P-Code: ")), input("Name: "), input("Family: "), input("Phone: "))
            elif sub == '4':
                print(c.search_patient(input("Name to search: ")))
            elif sub == '5':
                for r in c.show_patient(): print(r)

        elif choice == '2':
            print("\n-- Doctor Management --")
            print("1. Add | 2. Delete | 3. Update | 4. Search | 5. Show All")
            sub = input("Select: ")
            if sub == '1':
                c.insert_doctor(input("Name: "), input("Family: "), input("Specialty: "))
            elif sub == '2':
                c.delete_doctor(int(input("D-Code to delete: ")))
            elif sub == '3':
                c.update_doctor(int(input("D-Code: ")), input("Name: "), input("Family: "), input("Specialty: "))
            elif sub == '4':
                print(c.search_doctor(input("Name to search: ")))
            elif sub == '5':
                for r in c.show_doctor(): print(r)

        elif choice == '3':
            print("\n-- Appointment Management --")
            print("1. Add | 2. Delete | 3. Update | 4. Search | 5. Show All")
            sub = input("Select: ")
            if sub == '1':
                c.insert_appointment(int(input("P-Code: ")), int(input("D-Code: ")), input("Date: "))
            elif sub == '2':
                c.delete_appointment(int(input("A-Code to delete: ")))
            elif sub == '3':
                c.update_appointment(int(input("A-Code: ")), int(input("P-Code: ")), int(input("D-Code: ")), input("New Date: "))
            elif sub == '4':
                print(c.search_appointment(int(input("A-Code to search: "))))
            elif sub == '5':
                for r in c.show_appointment(): print(r)

        elif choice == '4':
            print("\n-- Invoice Management --")
            print("1. Add | 2. Delete | 3. Update | 4. Search | 5. Show All")
            sub = input("Select: ")
            if sub == '1':
                c.insert_invoice(int(input("A-Code: ")), float(input("Total: ")), input("Date: "))
            elif sub == '2':
                c.delete_invoice(int(input("I-Code to delete: ")))
            elif sub == '3':
                c.update_invoice(int(input("I-Code: ")), int(input("A-Code: ")), float(input("New Total: ")), input("New Date: "))
            elif sub == '4':
                print(c.search_invoice(int(input("I-Code to search: "))))
            elif sub == '5':
                for r in c.show_invoice(): print(r)

        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid selection!")

if __name__ == "__main__":
    main()
