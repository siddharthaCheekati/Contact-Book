
# Contact Book

## Description
A menu-driven Python contact management system developed
as Task 03 of the Python Programming Internship at UpStartInterns.

## Features
- Add new contacts.
- List all saved contacts.
- Search contacts using partial names.
- Edit existing contact details.
- Delete contacts.
- Store contacts permanently in a JSON file.
- Handle missing or corrupted JSON files.

## Technologies Used
- Python 3
- JSON Module
- Lists and Dictionaries
- File Handling
- Exception Handling

## How to Run

1. Download or clone this repository.
2. Open the project folder in a terminal.
3. Run the following command:

   python contact_book.py

4. Select an option from the menu.
5. Contacts are automatically saved in contacts.json.

## Design Decisions
- Each contact contains a name, phone number and email.
- Contacts are stored as dictionaries inside a list.
- Search is case-insensitive and supports partial names.
- Changes are automatically saved to the JSON file.
- The program starts with an empty contact list if the
  JSON file is missing or corrupted.
- Blank inputs during editing retain existing details.

## Author
Siddhartha Cheekati

## Internship
UpStartInterns - Python Programming
Task 03 - Contact Book