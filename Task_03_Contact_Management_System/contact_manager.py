
from uuid import uuid4

from storage import load_contacts, save_contacts
from validators import validate_name, validate_phone, validate_email


def add_contact(name, phone, email):
    name = name.strip()
    phone = phone.strip()
    email = email.strip().lower()

    if not validate_name(name):
        raise ValueError("Invalid contact name.")

    if not validate_phone(phone):
        raise ValueError("Invalid phone number.")

    if not validate_email(email):
        raise ValueError("Invalid email address.")

    contacts = load_contacts()

    for contact in contacts:
        if contact["phone"] == phone:
            raise ValueError("Phone number already exists.")

        if contact["email"].lower() == email:
            raise ValueError("Email address already exists.")

    new_contact = {
        "id": str(uuid4()),
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(new_contact)
    save_contacts(contacts)

    return new_contact


def get_all_contacts():
    return load_contacts()


def search_contacts(query):
    query = query.strip().lower()

    if not query:
        return []

    contacts = load_contacts()

    return [
        contact for contact in contacts
        if query in contact["name"].lower()
        or query in contact["phone"].lower()
        or query in contact["email"].lower()
    ]


def update_contact(contact_id, name, phone, email):
    name = name.strip()
    phone = phone.strip()
    email = email.strip().lower()

    if not validate_name(name):
        raise ValueError("Invalid contact name.")

    if not validate_phone(phone):
        raise ValueError("Invalid phone number.")

    if not validate_email(email):
        raise ValueError("Invalid email address.")

    contacts = load_contacts()

    target = None

    for contact in contacts:
        if contact["id"] == contact_id:
            target = contact
            break

    if target is None:
        raise ValueError("Contact not found.")

    for contact in contacts:
        if contact["id"] != contact_id:
            if contact["phone"] == phone:
                raise ValueError("Phone number already exists.")

            if contact["email"].lower() == email:
                raise ValueError("Email address already exists.")

    target["name"] = name
    target["phone"] = phone
    target["email"] = email

    save_contacts(contacts)

    return target


def delete_contact(contact_id):
    contacts = load_contacts()

    updated_contacts = [
        contact for contact in contacts
        if contact["id"] != contact_id
    ]

    if len(updated_contacts) == len(contacts):
        raise ValueError("Contact not found.")

    save_contacts(updated_contacts)

    return True
