
from contact_manager import (
    add_contact,
    get_all_contacts,
    search_contacts,
    update_contact,
    delete_contact
)


def display_banner():
    print("\n" + "=" * 55)
    print("          SMART CONTACT MANAGEMENT SYSTEM")
    print("                 PRODIGY INFOTECH")
    print("=" * 55)


def display_menu():
    print("\nMAIN MENU")
    print("-" * 45)
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    print("-" * 45)


def display_contacts(contacts):
    if not contacts:
        print("\nNo contacts found.")
        return

    print("\n" + "=" * 85)
    print(f"{'Name':<25}{'Phone':<20}{'Email':<35}")
    print("-" * 85)

    for contact in contacts:
        print(
            f"{contact['name']:<25}"
            f"{contact['phone']:<20}"
            f"{contact['email']:<35}"
        )

    print("=" * 85)


def add_new_contact():
    print("\nADD NEW CONTACT")

    try:
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email address: ")

        contact = add_contact(name, phone, email)

        print("\nContact added successfully!")
        print(f"Contact ID: {contact['id']}")

    except ValueError as error:
        print(f"\nError: {error}")


def view_contacts():
    contacts = get_all_contacts()
    display_contacts(contacts)


def search_contact():
    query = input("\nEnter name, phone or email to search: ")

    results = search_contacts(query)

    if results:
        print("\nSEARCH RESULTS")
        display_contacts(results)
    else:
        print("\nNo matching contacts found.")


def update_existing_contact():
    contacts = get_all_contacts()

    if not contacts:
        print("\nNo contacts available to update.")
        return

    display_contacts(contacts)

    contact_id = input("\nEnter Contact ID to update: ").strip()

    try:
        name = input("Enter new name: ")
        phone = input("Enter new phone number: ")
        email = input("Enter new email address: ")

        update_contact(contact_id, name, phone, email)

        print("\nContact updated successfully!")

    except ValueError as error:
        print(f"\nError: {error}")


def delete_existing_contact():
    contacts = get_all_contacts()

    if not contacts:
        print("\nNo contacts available to delete.")
        return

    display_contacts(contacts)

    contact_id = input("\nEnter Contact ID to delete: ").strip()

    confirmation = input(
        "Are you sure you want to delete this contact? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("\nDelete operation cancelled.")
        return

    try:
        delete_contact(contact_id)
        print("\nContact deleted successfully!")

    except ValueError as error:
        print(f"\nError: {error}")


def main():
    display_banner()

    while True:
        display_menu()

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            add_new_contact()

        elif choice == "2":
            view_contacts()

        elif choice == "3":
            search_contact()

        elif choice == "4":
            update_existing_contact()

        elif choice == "5":
            delete_existing_contact()

        elif choice == "6":
            print("\nThank you for using Contact Management System!")
            print("Have a great day!") 
            break

        else:
            print("\nInvalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()

