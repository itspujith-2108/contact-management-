import json
import os

FILENAME = "contacts.json"

def load_data():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(FILENAME, "w") as f:
        json.dump(data, f, indent=4)

def add_contact():
    data = load_data()
    name = input("Enter contact name: ").strip()
    if name in data:
        print(" Contact already exists!")
        return
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    data[name] = {"phone": phone, "email": email}
    save_data(data)
    print(f" Contact '{name}' added successfully!")

def show_all():
    data = load_data()
    if not data:
        print("No contacts found.")
        return
    print("\n--- All Contacts ---")
    for name, info in data.items():
        print(f"Name: {name}\nPhone: {info['phone']}\nEmail: {info['email']}\n")

def search_contact():
    data = load_data()
    key = input("Enter name or number to search: ").strip().lower()
    found = False
    for name, info in data.items():
        if key in name.lower() or key in info["phone"]:
            print(f"\n🔍 Found:\nName: {name}\nPhone: {info['phone']}\nEmail: {info['email']}")
            found = True
    if not found:
        print(" No contact found.")

def update_contact():
    data = load_data()
    name = input("Enter the name to update: ").strip()
    if name not in data:
        print(" Contact not found.")
        return
    print("Leave blank to keep current info.")
    new_phone = input(f"New phone ({data[name]['phone']}): ").strip()
    new_email = input(f"New email ({data[name]['email']}): ").strip()
    if new_phone:
        data[name]['phone'] = new_phone
    if new_email:
        data[name]['email'] = new_email
    save_data(data)
    print(" Contact updated successfully!")

def delete_contact():
    data = load_data()
    name = input("Enter name to delete: ").strip()
    if name in data:
        del data[name]
        save_data(data)
        print(f" Contact '{name}' deleted successfully!")
    else:
        print(" Contact not found.")
def main():
    while True:
        print("\n====== CONTACT BOOK ======")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        choice = input("Enter your choice: ")

        match choice:
            case "1": add_contact()
            case "2": show_all()
            case "3": search_contact()
            case "4": update_contact()
            case "5": delete_contact()
            case "6":
                print("👋 Goodbye!")
                break
            case _: print("Invalid option! Try again.")

if __name__ == "__main__":
    main()
