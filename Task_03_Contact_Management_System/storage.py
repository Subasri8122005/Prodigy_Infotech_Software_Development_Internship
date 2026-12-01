
import json
from pathlib import Path

CONTACT_FILE = Path(__file__).with_name("contacts.json")


def load_contacts():
    if not CONTACT_FILE.exists():
        return []

    try:
        with open(CONTACT_FILE, "r", encoding="utf-8") as file:
            contacts = json.load(file)

        return contacts if isinstance(contacts, list) else []

    except (json.JSONDecodeError, OSError):
        print("Warning: Unable to read contact data.")
        return []


def save_contacts(contacts):
    with open(CONTACT_FILE, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4, ensure_ascii=False)
