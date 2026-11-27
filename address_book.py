from collections import UserDict


class Field:
    """Base class for contact fields."""

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Store a contact name."""

    def __init__(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Contact name cannot be empty.")

        super().__init__(value)


class Phone(Field):
    """Store and validate a phone number."""

    def __init__(self, value):
        if not isinstance(value, str) or len(value) != 10 or not value.isdecimal():
            raise ValueError("Phone number must contain exactly 10 digits.")

        super().__init__(value)


class Record:
    """Store a contact name and phone numbers."""

    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        found_phone = self.find_phone(phone)

        if found_phone is None:
            raise ValueError("Phone number not found.")

        self.phones.remove(found_phone)

    def edit_phone(self, old_phone, new_phone):
        found_phone = self.find_phone(old_phone)

        if found_phone is None:
            raise ValueError("Phone number not found.")

        index = self.phones.index(found_phone)
        self.phones[index] = Phone(new_phone)

    def find_phone(self, phone):
        for saved_phone in self.phones:
            if saved_phone.value == phone:
                return saved_phone

        return None

    def __str__(self):
        phones = "; ".join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones}"


class AddressBook(UserDict):
    """Store and manage contact records."""

    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        del self.data[name]


if __name__ == "__main__":
    # Create a new address book
    book = AddressBook()

    # Create and add John's record
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")
    book.add_record(john_record)

    # Create and add Jane's record
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Display all records
    for name, record in book.data.items():
        print(record)

    # Find John and edit a phone number
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")
    print(john)

    # Find a specific phone number
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")

    # Delete Jane's record
    book.delete("Jane")
