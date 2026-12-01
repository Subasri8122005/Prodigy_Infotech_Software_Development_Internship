# Smart Contact Management System

**Internship:** Prodigy Infotech – Software Development Internship  
**Task:** Task 03  
**Language:** Python

## Project Overview

The Smart Contact Management System is a Python-based application that helps users manage their personal contacts through a simple menu-driven interface.

Users can add, view, search, update, and delete contacts. Contact information is stored permanently using a JSON file.

## Features

- Add new contacts
- View all saved contacts
- Search contacts by name, phone number, or email
- Update existing contact details
- Delete contacts with confirmation
- Validate names, phone numbers, and email addresses
- Prevent duplicate phone numbers and email addresses
- Store contact information using JSON
- Handle invalid inputs with error messages

## Technologies Used

- Python
- JSON
- Regular Expressions
- Pytest

## Project Structure

```text
Task_03_Contact_Management_System/
│
├── main.py
├── contact_manager.py
├── storage.py
├── validators.py
├── test_contacts.py
├── contacts.json
└── README.md
```

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
py main.py
```

## Main Menu

```text
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit
```

## Run Automated Tests

Install pytest if it is not already installed:

```bash
py -m pip install pytest
```

Run the tests:

```bash
py -m pytest -v
```

## Testing

The application includes automated tests for:

- Adding and viewing contacts
- Searching contacts
- Updating and deleting contacts
- Duplicate phone and email validation
- Invalid name, phone number, and email validation
- Empty search and nonexistent contact handling

**All 12 automated tests passed successfully.**

## Learning Outcomes

- Python functions and modules
- File handling with JSON
- Input validation using regular expressions
- Exception handling
- CRUD operations
- Automated testing using Pytest

## Author

**Subasri S**

Software Development Intern – Prodigy Infotech