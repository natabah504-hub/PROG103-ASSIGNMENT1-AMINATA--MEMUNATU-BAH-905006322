"""
Clinic Management System
Terminal-based application demonstrating structured programming,
variables, data types, decision structures, loops, and functions.
"""

# Constants
DEPARTMENTS = [
    "General Medicine",
    "Pediatrics",
    "Dentistry",
    "Dermatology",
    "ENT",
    "Gynecology"
]
DEPARTMENT_FEES = {
    "General Medicine": 500,
    "Pediatrics": 450,
    "Dentistry": 700,
    "Dermatology": 650,
    "ENT": 550,
    "Gynecology": 600
}

# Data storage for multiple patient records
patient_records = []


def print_header():
    print("\n" + "=" * 50)
    print("    CLINIC MANAGEMENT SYSTEM")
    print("=" * 50)


def get_integer_input(prompt, minimum=None, maximum=None):
    while True:
        value = input(prompt).strip()
        if not value:
            print("Input cannot be empty. Please enter a value.")
            continue

        if not value.isdigit():
            print("Invalid input. Please enter a whole number.")
            continue

        number = int(value)
        if minimum is not None and number < minimum:
            print(f"Value must be at least {minimum}.")
            continue
        if maximum is not None and number > maximum:
            print(f"Value must be at most {maximum}.")
            continue

        return number


def get_nonempty_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field is required. Please type something.")


def choose_department():
    print("\nChoose Department:")
    for index, department in enumerate(DEPARTMENTS, start=1):
        print(f"  {index}. {department}")
    choice = get_integer_input("Select department number: ", 1, len(DEPARTMENTS))
    return DEPARTMENTS[choice - 1]


def calculate_bill(department, age):
    base_fee = DEPARTMENT_FEES.get(department, 500)
    discount = 0

    if age < 5:
        discount = 0.25
    elif age >= 60:
        discount = 0.15
    elif department == "Dentistry":
        discount = 0.05
    else:
        discount = 0

    total_fee = base_fee - (base_fee * discount)
    return base_fee, discount, total_fee


def add_patient_record():
    print_header()
    print("Add New Patient Record")
    patient_id = get_nonempty_text("Enter patient ID: ")
    patient_name = get_nonempty_text("Enter patient name: ")
    patient_age = get_integer_input("Enter patient age: ", 0, 120)
    patient_gender = get_nonempty_text("Enter gender (M/F/O): ")
    patient_department = choose_department()
    symptoms = get_nonempty_text("Enter symptoms or reason for visit: ")

    base_fee, discount, total_fee = calculate_bill(patient_department, patient_age)

    patient = {
        "id": patient_id,
        "name": patient_name,
        "age": patient_age,
        "gender": patient_gender.upper(),
        "department": patient_department,
        "symptoms": symptoms,
        "base_fee": base_fee,
        "discount_rate": discount,
        "total_fee": total_fee
    }
    patient_records.append(patient)

    print("\nPatient record successfully added.")
    print(f"Billing: Base fee = {base_fee}, discount = {discount * 100:.0f}%, total = {total_fee}")


def show_all_patients():
    print_header()
    if not patient_records:
        print("No patient records found. Add records first.")
        return

    for index, patient in enumerate(patient_records, start=1):
        print(f"\nRecord {index}")
        print(f"  ID: {patient['id']}")
        print(f"  Name: {patient['name']}")
        print(f"  Age: {patient['age']}")
        print(f"  Gender: {patient['gender']}")
        print(f"  Department: {patient['department']}")
        print(f"  Symptoms: {patient['symptoms']}")
        print(f"  Consultation Fee: {patient['total_fee']}")


def find_patient_by_id():
    print_header()
    if not patient_records:
        print("There are no records to search.")
        return

    search_id = get_nonempty_text("Enter patient ID to search: ")
    matches = [p for p in patient_records if p["id"] == search_id]

    if matches:
        patient = matches[0]
        print("\nPatient record found:")
        print(f"  ID: {patient['id']}")
        print(f"  Name: {patient['name']}")
        print(f"  Age: {patient['age']}")
        print(f"  Gender: {patient['gender']}")
        print(f"  Department: {patient['department']}")
        print(f"  Symptoms: {patient['symptoms']}")
        print(f"  Base Fee: {patient['base_fee']}")
        print(f"  Discount Rate: {patient['discount_rate'] * 100:.0f}%")
        print(f"  Total Fee: {patient['total_fee']}")
    else:
        print("No record matches the provided patient ID.")


def display_summary_report():
    print_header()
    if not patient_records:
        print("No records available for a summary report.")
        return

    total_patients = len(patient_records)
    total_revenue = sum(patient["total_fee"] for patient in patient_records)
    average_fee = total_revenue / total_patients

    department_counts = {}
    for patient in patient_records:
        department_counts[patient["department"]] = department_counts.get(patient["department"], 0) + 1

    print(f"Total patients registered: {total_patients}")
    print(f"Total expected revenue: {total_revenue:.2f}")
    print(f"Average consultation fee: {average_fee:.2f}")
    print("Patients by department:")
    for department, count in department_counts.items():
        print(f"  {department}: {count}")


def main_menu():
    while True:
        print_header()
        print("1. Add patient record")
        print("2. Show all patient records")
        print("3. Search patient by ID")
        print("4. Show summary report")
        print("5. Exit application")

        choice = get_integer_input("Choose an option (1-5): ", 1, 5)

        if choice == 1:
            add_patient_record()
        elif choice == 2:
            show_all_patients()
        elif choice == 3:
            find_patient_by_id()
        elif choice == 4:
            display_summary_report()
        else:
            print("Exiting the system. Thank you.")
            break


def main():
    print("Welcome to the Clinic Management System.")
    print("This program handles multiple patient records and billing logic.")
    main_menu()


if __name__ == "__main__":
    main()