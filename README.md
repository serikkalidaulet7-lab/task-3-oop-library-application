# Wirtualna biblioteka

## Temat aplikacji

Projekt przedstawia małą bibliotekę, która przechowuje książki, czasopisma i czytelników. Czytelnik może wypożyczyć dostępną pozycję. Biblioteka zapisuje datę wypożyczenia, termin zwrotu i późniejszy zwrot. Książki i czasopisma mają różne okresy wypożyczenia.

To prosta aplikacja konsolowa z przykładowymi danymi. Została napisana w Pythonie.

## Klasy

| Klasa | Odpowiedzialność | Główne właściwości i metody |
|---|---|---|
| LibraryItem | Abstrakcja dla pozycji katalogu; kontroluje jej dostępność. | id, title, is_available, loan_period_days, describe() |
| Book | Reprezentuje książkę. | author, loan_period_days = 21, własna implementacja describe() |
| Magazine | Reprezentuje czasopismo. | issue_number, loan_period_days = 7, własna implementacja describe() |
| Member | Przechowuje dane czytelnika. | id, name |
| Loan | Łączy czytelnika z pozycją i przechowuje daty wypożyczenia. | id, item, member, borrowed_on, due_on, returned_on, is_active |
| Library | Zarządza katalogiem, czytelnikami i historią wypożyczeń. | items, members, loans, add_item(), register_member(), borrow_item(), return_item() |

Identyfikatory książki/czasopisma oraz czytelnika są przekazywane do konstruktorów. Identyfikator wypożyczenia tworzy biblioteka.

## Relacje między klasami

- Book i Magazine dziedziczą po LibraryItem: każdy z tych obiektów jest pozycją biblioteczną.
- Library przechowuje kolekcje LibraryItem, Member i Loan. To agregacja obiektów zarządzanych przez bibliotekę.
- Loan przechowuje referencję do jednej pozycji i jednego czytelnika. Oba obiekty otrzymuje przez konstruktor.
- Library.borrow_item(item_id, member_id) przyjmuje identyfikatory, wyszukuje obiekty i tworzy Loan.
- Czytelnik może mieć wiele wypożyczeń w historii. Po zwrocie tę samą pozycję można wypożyczyć ponownie.

## Zasady OOP

### Enkapsulacja

Dostępność pozycji jest przechowywana w polu _is_available. Można ją odczytać przez właściwość is_available, ale nie można ustawić bezpośrednio. Zmiana następuje przez operacje wypożyczenia i zwrotu. Identyfikatory i nazwy również udostępniane są tylko do odczytu. Konstruktor sprawdza wymagane dane.

### Dziedziczenie

Book i Magazine dziedziczą po LibraryItem, ponieważ książka i czasopismo są rodzajami pozycji bibliotecznej.

### Polimorfizm

Biblioteka przechowuje pozycje jako LibraryItem. Program wywołuje dla każdej z nich tę samą metodę describe() i odczytuje loan_period_days. Książka i czasopismo zwracają różne opisy oraz różne terminy wypożyczenia.

### Abstrakcja

LibraryItem jest klasą abstrakcyjną. Wymaga od klas pochodnych określenia metody describe() i właściwości loan_period_days. Wspólna logika dostępności znajduje się w klasie bazowej.

## Uruchomienie

Wymagany jest Python 3.10 lub nowszy.

~~~bash
python3 python/library_app.py
~~~

Testy:

~~~bash
python3 -m unittest discover -s tests -v
~~~

## Przykładowy przebieg

~~~text
Library catalogue:
- Book: The Hobbit by J.R.R. Tolkien (21 days)
- Magazine: Science Today, issue 12 (7 days)

Anna Kowalska borrowed The Hobbit.
Due date: [data wypożyczenia + 21 dni]
Returned: The Hobbit. Available: True
Loans recorded: 1
~~~

## Wsparcie AI

AI wykorzystano jako wsparcie przy planowaniu klas, przygotowaniu kodu i sprawdzeniu działania metod. Program i opis należy przeczytać i umieć omówić.
