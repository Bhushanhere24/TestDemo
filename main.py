"""
Author: CitiAuthor
Version: V1.0
"""

from patient import Patient
import patient_manager

def print_menu():
    """
    Print the main menu options for the Patient Management System.
    """
    print("\nPatient Management System")
    print("1. Add Patient")
    print("2. View All Patients")
    print("3. Find Patient by ID")
    print("4. Update Patient")
    print("5. Delete Patient")
    print("6. Exit")

def main():
    """
    Main function to run the Patient Management System CLI.
    Handles user input and invokes CRUD operations.
    """
    while True:
        print_menu()
        choice = input("Enter choice: ")
        if choice == "1":
            pid = input("ID: ")
            name = input("Name: ")
            age = int(input("Age: "))
            gender = input("Gender: ")
            diagnosis = input("Diagnosis: ")
            patient = Patient(pid, name, age, gender, diagnosis)
            patient_manager.add_patient(patient)
            print("Patient added.")
        elif choice == "2":
            patients = patient_manager.get_all_patients()
            for p in patients:
                print(p.to_dict())
        elif choice == "3":
            pid = input("Enter Patient ID: ")
            patient = patient_manager.find_patient_by_id(pid)
            if patient:
                print(patient.to_dict())
            else:
                print("Patient not found.")
        elif choice == "4":
            pid = input("Enter Patient ID to update: ")
            field = input("Field to update (name, age, gender, diagnosis): ")
            value = input("New value: ")
            updated = patient_manager.update_patient(pid, {field: value})
            if updated:
                print("Patient updated.")
            else:
                print("Patient not found.")
        elif choice == "5":
            pid = input("Enter Patient ID to delete: ")
            deleted = patient_manager.delete_patient(pid)
            if deleted:
                print("Patient deleted.")
            else:
                print("Patient not found.")
        elif choice == "6":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

# Summary:
# This file provides the command-line interface for the Patient Management System, allowing users to perform CRUD operations interactively.
