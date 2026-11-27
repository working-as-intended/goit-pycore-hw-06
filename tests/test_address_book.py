import unittest

from address_book import AddressBook, Name, Phone, Record


class TestPhone(unittest.TestCase):

    def test_valid_phone(self):
        phone = Phone("0501234567")
        self.assertEqual(phone.value, "0501234567")

    def test_invalid_phone(self):
        invalid_phones = [
            "123456789",
            "12345678901",
            "12345abc90",
            "12345-7890",
            "",
            1234567890,
        ]

        for phone in invalid_phones:
            with self.subTest(phone=phone):
                with self.assertRaises(ValueError):
                    Phone(phone)


class TestRecord(unittest.TestCase):

    def setUp(self):
        self.record = Record("John")

    def test_create_record(self):
        self.assertIsInstance(self.record.name, Name)
        self.assertEqual(self.record.name.value, "John")
        self.assertEqual(self.record.phones, [])

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            Record("")

    def test_add_phone(self):
        self.record.add_phone("1234567890")
        self.record.add_phone("5555555555")

        self.assertEqual(len(self.record.phones), 2)
        self.assertIsInstance(self.record.phones[0], Phone)
        self.assertEqual(self.record.phones[0].value, "1234567890")
        self.assertEqual(self.record.phones[1].value, "5555555555")

    def test_add_invalid_phone(self):
        with self.assertRaises(ValueError):
            self.record.add_phone("123")

        self.assertEqual(self.record.phones, [])

    def test_find_phone(self):
        self.record.add_phone("1234567890")

        found_phone = self.record.find_phone("1234567890")

        self.assertIsInstance(found_phone, Phone)
        self.assertEqual(found_phone.value, "1234567890")
        self.assertIsNone(self.record.find_phone("5555555555"))

    def test_remove_phone(self):
        self.record.add_phone("1234567890")
        self.record.add_phone("5555555555")
        self.record.remove_phone("1234567890")

        self.assertEqual(len(self.record.phones), 1)
        self.assertEqual(self.record.phones[0].value, "5555555555")

    def test_edit_phone(self):
        self.record.add_phone("1234567890")
        self.record.add_phone("5555555555")
        self.record.edit_phone("1234567890", "1112223333")

        self.assertEqual(self.record.phones[0].value, "1112223333")
        self.assertEqual(self.record.phones[1].value, "5555555555")

    def test_edit_invalid_phone(self):
        self.record.add_phone("1234567890")

        with self.assertRaises(ValueError):
            self.record.edit_phone("1234567890", "123")

        self.assertEqual(self.record.phones[0].value, "1234567890")

    def test_missing_phone(self):
        with self.assertRaises(ValueError):
            self.record.remove_phone("1234567890")

        with self.assertRaises(ValueError):
            self.record.edit_phone("1234567890", "1112223333")

    def test_string_representation(self):
        self.record.add_phone("1234567890")
        self.record.add_phone("5555555555")

        self.assertEqual(
            str(self.record),
            "Contact name: John, phones: 1234567890; 5555555555",
        )


class TestAddressBook(unittest.TestCase):

    def setUp(self):
        self.book = AddressBook()
        self.record = Record("John")

    def test_add_record(self):
        self.book.add_record(self.record)

        self.assertEqual(self.book.data["John"], self.record)

    def test_find_record(self):
        self.book.add_record(self.record)

        self.assertIs(self.book.find("John"), self.record)
        self.assertIsNone(self.book.find("Jane"))

    def test_delete_record(self):
        self.book.add_record(self.record)
        self.book.delete("John")

        self.assertNotIn("John", self.book.data)

    def test_delete_missing_record(self):
        with self.assertRaises(KeyError):
            self.book.delete("Jane")


if __name__ == "__main__":
    unittest.main()
