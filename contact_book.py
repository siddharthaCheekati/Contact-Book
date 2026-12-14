import json
FILE_NAME = "contacts.json"
def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        if isinstance(data, list) and all(
            isinstance(c, dict) and all(
                isinstance(c.get(k), str)
                for k in ("name", "phone", "email")
            ) for c in data
        ):
            return data
        return []
    except (FileNotFoundError, ValueError):
        return []

contacts = load_contacts()

def save_contacts():
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name or not phone:
        print("Name and phone cannot be empty!")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts()
    print("Contact added successfully!")

def list_contacts():
    if not contacts:
        print("No contacts found!")
        return

    print("\n ALL CONTACTS ")

    for i, contact in enumerate(contacts, 1):
        print(f"\nContact {i}")
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])

def search_contacts():
    keyword = input("Enter name to search: ").strip().lower()
    found = False

    for contact in contacts:
        if keyword in contact["name"].lower():
            print("\nName:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            found = True

    if not found:
        print("No matching contacts found!")

def select_contact():
    list_contacts()

    if not contacts:
        return None

    try:
        number = int(input("\nEnter contact number: "))

        if 1 <= number <= len(contacts):
            return number - 1

        print("Invalid contact number!")

    except ValueError:
        print("Please enter a valid number!")

    return None

def edit_contact():
    index = select_contact()

    if index is None:
        return

    contact = contacts[index]

    print("Leave blank to keep existing details.")

    name = input("Enter new name: ").strip()
    phone = input("Enter new phone: ").strip()
    email = input("Enter new email: ").strip()

    contact["name"] = name or contact["name"]
    contact["phone"] = phone or contact["phone"]
    contact["email"] = email or contact["email"]

    save_contacts()
    print("Contact updated successfully!")

def delete_contact():
    index = select_contact()

    if index is None:
        return

    contacts.pop(index)
    save_contacts()
    print("Contact deleted successfully!")

while True:
    print("\n CONTACT BOOK ")
    print("1. Add Contact")
    print("2. List Contacts")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        list_contacts()
    elif choice == "3":
        search_contacts()
    elif choice == "4":
        edit_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Thank you for using Contact Book!")
        break
    else:
        print("Invalid choice! Please try again.")