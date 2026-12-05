from abc import ABC, abstractmethod
from datetime import date, timedelta


class LibraryItem(ABC):
    def __init__(self, item_id: str, title: str) -> None:
        self._id = self._required_text(item_id, "item_id")
        self._title = self._required_text(title, "title")
        self._is_available = True

    @staticmethod
    def _required_text(value: str, name: str) -> str:
        if not value or not value.strip():
            raise ValueError(f"{name} cannot be empty.")
        return value.strip()

    @property
    def id(self) -> str:
        return self._id

    @property
    def title(self) -> str:
        return self._title

    @property
    def is_available(self) -> bool:
        return self._is_available

    @property
    @abstractmethod
    def loan_period_days(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def describe(self) -> str:
        raise NotImplementedError

    def _mark_borrowed(self) -> None:
        if not self._is_available:
            raise ValueError("This item is already borrowed.")
        self._is_available = False

    def _mark_returned(self) -> None:
        self._is_available = True


class Book(LibraryItem):
    def __init__(self, item_id: str, title: str, author: str) -> None:
        super().__init__(item_id, title)
        self._author = self._required_text(author, "author")

    @property
    def author(self) -> str:
        return self._author

    @property
    def loan_period_days(self) -> int:
        return 21

    def describe(self) -> str:
        return f"Book: {self.title} by {self.author}"


class Magazine(LibraryItem):
    def __init__(self, item_id: str, title: str, issue_number: int) -> None:
        super().__init__(item_id, title)
        if issue_number < 1:
            raise ValueError("issue_number must be positive.")
        self._issue_number = issue_number

    @property
    def issue_number(self) -> int:
        return self._issue_number

    @property
    def loan_period_days(self) -> int:
        return 7

    def describe(self) -> str:
        return f"Magazine: {self.title}, issue {self.issue_number}"


class Member:
    def __init__(self, member_id: str, name: str) -> None:
        self._id = self._required_text(member_id, "member_id")
        self._name = self._required_text(name, "name")

    @staticmethod
    def _required_text(value: str, name: str) -> str:
        if not value or not value.strip():
            raise ValueError(f"{name} cannot be empty.")
        return value.strip()

    @property
    def id(self) -> str:
        return self._id

    @property
    def name(self) -> str:
        return self._name


class Loan:
    def __init__(
        self,
        loan_id: str,
        item: LibraryItem,
        member: Member,
        borrowed_on: date,
    ) -> None:
        self._id = loan_id
        self._item = item
        self._member = member
        self._borrowed_on = borrowed_on
        self._returned_on: date | None = None

    @property
    def id(self) -> str:
        return self._id

    @property
    def item(self) -> LibraryItem:
        return self._item

    @property
    def member(self) -> Member:
        return self._member

    @property
    def borrowed_on(self) -> date:
        return self._borrowed_on

    @property
    def due_on(self) -> date:
        return self._borrowed_on + timedelta(days=self._item.loan_period_days)

    @property
    def returned_on(self) -> date | None:
        return self._returned_on

    @property
    def is_active(self) -> bool:
        return self._returned_on is None

    def _close(self, returned_on: date) -> None:
        if not self.is_active:
            raise ValueError("This loan is already closed.")
        if returned_on < self._borrowed_on:
            raise ValueError("Return date cannot be before borrow date.")
        self._returned_on = returned_on
        self._item._mark_returned()


class Library:
    def __init__(self) -> None:
        self._items: dict[str, LibraryItem] = {}
        self._members: dict[str, Member] = {}
        self._loans: list[Loan] = []
        self._next_loan_number = 1

    @property
    def items(self) -> tuple[LibraryItem, ...]:
        return tuple(self._items.values())

    @property
    def members(self) -> tuple[Member, ...]:
        return tuple(self._members.values())

    @property
    def loans(self) -> tuple[Loan, ...]:
        return tuple(self._loans)

    def add_item(self, item: LibraryItem) -> None:
        if item.id in self._items:
            raise ValueError("An item with this ID already exists.")
        self._items[item.id] = item

    def register_member(self, member: Member) -> None:
        if member.id in self._members:
            raise ValueError("A member with this ID already exists.")
        self._members[member.id] = member

    def borrow_item(
        self,
        item_id: str,
        member_id: str,
        borrowed_on: date | None = None,
    ) -> Loan:
        item = self._items.get(item_id)
        member = self._members.get(member_id)
        if item is None:
            raise ValueError("Item not found.")
        if member is None:
            raise ValueError("Member not found.")
        if not item.is_available:
            raise ValueError("This item is already borrowed.")

        loan = Loan(
            f"L{self._next_loan_number:03d}",
            item,
            member,
            borrowed_on or date.today(),
        )
        item._mark_borrowed()
        self._loans.append(loan)
        self._next_loan_number += 1
        return loan

    def return_item(
        self,
        item_id: str,
        returned_on: date | None = None,
    ) -> Loan:
        for loan in self._loans:
            if loan.item.id == item_id and loan.is_active:
                loan._close(returned_on or date.today())
                return loan
        raise ValueError("There is no active loan for this item.")


def main() -> None:
    library = Library()
    book = Book("B001", "The Hobbit", "J.R.R. Tolkien")
    magazine = Magazine("M001", "Science Today", 12)
    member = Member("U001", "Anna Kowalska")

    library.add_item(book)
    library.add_item(magazine)
    library.register_member(member)

    print("Library catalogue:")
    for item in library.items:
        print(f"- {item.describe()} ({item.loan_period_days} days)")

    loan = library.borrow_item(book.id, member.id)
    print(f"\n{loan.member.name} borrowed {loan.item.title}.")
    print(f"Due date: {loan.due_on.isoformat()}")
    library.return_item(book.id)
    print(f"Returned: {book.title}. Available: {book.is_available}")
    print(f"Loans recorded: {len(library.loans)}")


if __name__ == "__main__":
    main()
