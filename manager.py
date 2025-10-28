import json
import os

# File to store contacts
FILE_NAME = "contacts.json"

# Load contacts from file (if exists)
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save contacts to file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# Add a new contact
def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()

    if not name or not phone:
        print("⚠️ Name and phone number cannot be empty!")
        return

    # Check for duplicate
    for c in contacts:
        if c["name"].lower() == name.lower():
            print("⚠️ Contact with this name already exists!")
            return

    contacts.append({"name": name, "phone": phone})
    save_contacts(contacts)
    print("✅ Contact added successfully!")

# Search contacts
def search_contact(contacts):
    query = input("Enter name to search: ").strip().lower()
    results = [c for c in contacts if query in c["name"].lower()]

    if results:
        print("\n🔍 Search Results:")
        for c in results:
            print(f"📞 {c['name']} — {c['phone']}")
    else:
        print("❌ No contacts found.")

# Display all contacts
def display_contacts(contacts):
    if not contacts:
        print("📭 No contacts to display.")
        return
    print("\n📒 Contact List:")
    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c['name']} — {c['phone']}")

# Delete a contact
def delete_contact(contacts):
    display_contacts(contacts)
    name = input("\nEnter the name of contact to delete: ").strip()
    for c in contacts:
        if c["name"].lower() == name.lower():
            contacts.remove(c)
            save_contacts(contacts)
            print("🗑️ Contact deleted successfully!")
            return
    print("❌ Contact not found.")

# Main menu
def main():
    contacts = load_contacts()

    while True:
        print("\n===== 📞 Contact Management System =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Display All Contacts")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            display_contacts(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("⚠️ Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
