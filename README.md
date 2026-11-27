# Python Core — Homework 6

## Address Book

An object-oriented address book implementation for managing contacts and their phone numbers.

## Features

- Creating, finding, and deleting contact records.
- Adding, removing, editing, and finding phone numbers.
- Validating phone numbers to ensure they contain exactly 10 digits.
- Supporting multiple phone numbers per contact.

## Classes

| Class | Description |
|---|---|
| `Field` | Base class for contact fields. |
| `Name` | Stores a contact name. |
| `Phone` | Stores and validates a phone number. |
| `Record` | Manages a contact name and phone numbers. |
| `AddressBook` | Stores and manages contact records. |

## Requirements

- Python 3.14.8 (development environment).
- No external dependencies.

## Usage

Run the demonstration:

```bash
python3 address_book.py
```

## Testing

Run the automated tests:

```bash
python3 -m unittest discover -s tests -v
```

The test suite contains 16 unit tests covering core functionality, input validation, and error handling.

## Scope

This assignment focuses on the object-oriented data model. Integration with the CLI assistant will be implemented in the next homework assignment.