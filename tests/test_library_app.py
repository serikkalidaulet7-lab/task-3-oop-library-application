import unittest
from datetime import date

from python.library_app import Book, Library, Magazine, Member


class LibraryAppTests(unittest.TestCase):
    def setUp(self) -> None:
        self.library = Library()
        self.book = Book("B001", "The Hobbit", "J.R.R. Tolkien")
        self.magazine = Magazine("M001", "Science Today", 12)
        self.member = Member("U001", "Anna Kowalska")
        self.library.add_item(self.book)
        self.library.add_item(self.magazine)
        self.library.register_member(self.member)

    def test_borrow_and_return_updates_availability(self) -> None:
        start = date(2026, 12, 1)
        loan = self.library.borrow_item("B001", "U001", start)

        self.assertEqual(loan.id, "L001")
        self.assertEqual(loan.due_on, date(2026, 12, 22))
        self.assertTrue(loan.is_active)
        self.assertFalse(self.book.is_available)

        self.library.return_item("B001", date(2026, 12, 5))
        self.assertFalse(loan.is_active)
        self.assertEqual(loan.returned_on, date(2026, 12, 5))
        self.assertTrue(self.book.is_available)

    def test_polymorphism_uses_each_item_type(self) -> None:
        self.assertEqual(
            [item.describe() for item in self.library.items],
            [
                "Book: The Hobbit by J.R.R. Tolkien",
                "Magazine: Science Today, issue 12",
            ],
        )
        self.assertEqual(
            [item.loan_period_days for item in self.library.items],
            [21, 7],
        )

    def test_availability_cannot_be_set_directly(self) -> None:
        with self.assertRaises(AttributeError):
            self.book.is_available = False

    def test_cannot_borrow_unavailable_item_twice(self) -> None:
        self.library.borrow_item("B001", "U001")
        with self.assertRaisesRegex(ValueError, "already borrowed"):
            self.library.borrow_item("B001", "U001")

    def test_unknown_item_and_member_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "Item not found"):
            self.library.borrow_item("missing", "U001")
        with self.assertRaisesRegex(ValueError, "Member not found"):
            self.library.borrow_item("B001", "missing")

    def test_duplicate_ids_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "item with this ID"):
            self.library.add_item(Book("B001", "Another book", "Some Author"))
        with self.assertRaisesRegex(ValueError, "member with this ID"):
            self.library.register_member(Member("U001", "Another member"))

    def test_return_date_cannot_precede_borrow_date(self) -> None:
        self.library.borrow_item("B001", "U001", date(2026, 12, 5))
        with self.assertRaisesRegex(ValueError, "before borrow date"):
            self.library.return_item("B001", date(2026, 12, 4))


if __name__ == "__main__":
    unittest.main()
