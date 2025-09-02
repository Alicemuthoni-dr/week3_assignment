from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Optional

class Book(ABC):
    """Abstract base class for all books"""
    
    def __init__(self, title: str, author: str, isbn: str, 
                 publication_year: int, pages: int, genre: str):
        self._title = title
        self._author = author
        self._isbn = isbn
        self._publication_year = publication_year
        self._pages = pages
        self._genre = genre
        self._is_borrowed = False
        self._borrow_date = None
        self._rating = 0.0
        self._reviews = []
    
    # Encapsulation: Using properties to control access
    @property
    def title(self) -> str:
        return self._title
    
    @property
    def author(self) -> str:
        return self._author
    
    @property
    def isbn(self) -> str:
        return self._isbn
    
    @property
    def publication_year(self) -> int:
        return self._publication_year
    
    @property
    def pages(self) -> int:
        return self._pages
    
    @property
    def genre(self) -> str:
        return self._genre
    
    @property
    def is_borrowed(self) -> bool:
        return self._is_borrowed
    
    @property
    def age(self) -> int:
        return datetime.now().year - self._publication_year
    
    # Abstract method for polymorphism
    @abstractmethod
    def get_description(self) -> str:
        pass
    
    def borrow_book(self) -> bool:
        if not self._is_borrowed:
            self._is_borrowed = True
            self._borrow_date = datetime.now()
            return True
        return False
    
    def return_book(self) -> None:
        self._is_borrowed = False
        self._borrow_date = None
    
    def add_review(self, review: str, rating: float) -> None:
        self._reviews.append(review)
        if self._rating == 0:
            self._rating = rating
        else:
            self._rating = (self._rating + rating) / 2
    
    def get_average_rating(self) -> float:
        return self._rating
    
    def __str__(self) -> str:
        return f"{self._title} by {self._author} ({self._publication_year})"

# Fiction Books
class FictionBook(Book):
    def __init__(self, title: str, author: str, isbn: str, 
                 publication_year: int, pages: int, subgenre: str):
        super().__init__(title, author, isbn, publication_year, pages, "Fiction")
        self._subgenre = subgenre  # Romance, Fantasy, Sci-Fi, etc.
    
    def get_description(self) -> str:
        return f"A {self._subgenre} fiction book: {self._title} by {self._author}"
    
    def set_subgenre(self, subgenre: str) -> None:
        self._subgenre = subgenre

# Jenny Han's books would be a specific type of fiction
class RomanceFiction(FictionBook):
    def __init__(self, title: str, author: str, isbn: str, 
                 publication_year: int, pages: int, target_audience: str):
        super().__init__(title, author, isbn, publication_year, pages, "Romance")
        self._target_audience = target_audience  # YA, Adult, etc.
    
    def get_description(self) -> str:
        return f"Romance novel for {self._target_audience}: {self._title}"

# Non-Fiction Books
class NonFictionBook(Book):
    def __init__(self, title: str, author: str, isbn: str, 
                 publication_year: int, pages: int, subject: str):
        super().__init__(title, author, isbn, publication_year, pages, "Non-Fiction")
        self._subject = subject
    
    def get_description(self) -> str:
        return f"Non-fiction book about {self._subject}: {self._title}"

# Motivational Books
class MotivationalBook(NonFictionBook):
    def __init__(self, title: str, author: str, isbn: str, 
                 publication_year: int, pages: int, focus_area: str):
        super().__init__(title, author, isbn, publication_year, pages, "Motivation")
        self._focus_area = focus_area  # Productivity, Success, Happiness, etc.
        self._action_steps = []
    
    def add_action_step(self, step: str) -> None:
        self._action_steps.append(step)
    
    def get_action_steps(self) -> List[str]:
        return self._action_steps
    
    def get_description(self) -> str:
        return f"Motivational book focusing on {self._focus_area}: {self._title}"

# Self Development Books
class SelfDevelopmentBook(NonFictionBook):
    def __init__(self, title: str, author: str, isbn: str, 
                 publication_year: int, pages: int, development_area: str):
        super().__init__(title, author, isbn, publication_year, pages, "Self-Development")
        self._development_area = development_area  # Psychology, Habits, etc.
        self._exercises = []
    
    def add_exercise(self, exercise: str) -> None:
        self._exercises.append(exercise)
    
    def get_exercises(self) -> List[str]:
        return self._exercises
    
    def get_description(self) -> str:
        return f"Self-development book about {self._development_area}: {self._title}"

# Historical Books
class HistoricalBook(NonFictionBook):
    def __init__(self, title: str, author: str, isbn: str, 
                 publication_year: int, pages: int, historical_period: str):
        super().__init__(title, author, isbn, publication_year, pages, "History")
        self._historical_period = historical_period
        self._timeline_events = []
    
    def add_timeline_event(self, event: str, year: int) -> None:
        self._timeline_events.append((event, year))
    
    def get_timeline(self) -> List[tuple]:
        return sorted(self._timeline_events, key=lambda x: x[1])
    
    def get_description(self) -> str:
        return f"Historical book about {self._historical_period}: {self._title}"

# Christian Books
class ChristianBook(NonFictionBook):
    def __init__(self, title: str, author: str, isbn: str, 
                 publication_year: int, pages: int, biblical_topic: str):
        super().__init__(title, author, isbn, publication_year, pages, "Christian")
        self._biblical_topic = biblical_topic
        self._scripture_references = []
    
    def add_scripture_reference(self, book: str, chapter: int, verse: int) -> None:
        self._scripture_references.append(f"{book} {chapter}:{verse}")
    
    def get_scripture_references(self) -> List[str]:
        return self._scripture_references
    
    def get_description(self) -> str:
        return f"Christian book about {self._biblical_topic}: {self._title}"

# Articles (shorter than books)
class Article(Book):
    def __init__(self, title: str, author: str, isbn: str, 
                 publication_year: int, pages: int, journal: str):
        super().__init__(title, author, isbn, publication_year, pages, "Article")
        self._journal = journal
        self._doi = None
    
    def set_doi(self, doi: str) -> None:
        self._doi = doi
    
    def get_description(self) -> str:
        return f"Academic article in {self._journal}: {self._title}"
    
    def is_short_read(self) -> bool:
        return self._pages <= 20

# Library class to manage books
class Library:
    def __init__(self):
        self._books = []
    
    def add_book(self, book: Book) -> None:
        self._books.append(book)
    
    def find_books_by_author(self, author: str) -> List[Book]:
        return [book for book in self._books if book.author.lower() == author.lower()]
    
    def find_books_by_genre(self, genre: str) -> List[Book]:
        return [book for book in self._books if book.genre.lower() == genre.lower()]
    
    def get_total_books(self) -> int:
        return len(self._books)
    
    def display_all_books(self) -> None:
        for book in self._books:
            print(f"- {book}")

# Demonstration of the system
def main():
    # Create a library
    library = Library()
    
    # Create different types of books (polymorphism in action)
    jenny_han_book = RomanceFiction(
        "To All the Boys I've Loved Before", "Jenny Han", "978-1-4424-5936-8",
        2014, 355, "Young Adult"
    )
    
    deep_work = MotivationalBook(
        "Deep Work", "Cal Newport", "978-1-4555-3649-1",
        2016, 296, "Productivity"
    )
    deep_work.add_action_step("Schedule deep work sessions")
    deep_work.add_action_step("Eliminate distractions")
    
    robert_greene_book = SelfDevelopmentBook(
        "The 48 Laws of Power", "Robert Greene", "978-0-14-028019-7",
        1998, 452, "Power Dynamics"
    )
    robert_greene_book.add_exercise("Analyze historical power structures")
    
    historical_book = HistoricalBook(
        "A People's History of the United States", "Howard Zinn", "978-0-06-083865-2",
        1980, 729, "American History"
    )
    historical_book.add_timeline_event("American Revolution", 1776)
    
    christian_book = ChristianBook(
        "Mere Christianity", "C.S. Lewis", "978-0-06-065292-0",
        1952, 227, "Christian Apologetics"
    )
    christian_book.add_scripture_reference("John", 1, 1)
    
    article = Article(
        "The Impact of Digital Media on Reading Habits", "Jane Smith", "123-456-789",
        2023, 15, "Journal of Digital Studies"
    )
    
    # Add books to library
    library.add_book(jenny_han_book)
    library.add_book(deep_work)
    library.add_book(robert_greene_book)
    library.add_book(historical_book)
    library.add_book(christian_book)
    library.add_book(article)
    
    # Demonstrate polymorphism
    print("=== BOOK DESCRIPTIONS ===")
    books = [jenny_han_book, deep_work, robert_greene_book, historical_book, christian_book, article]
    
    for book in books:
        print(book.get_description())
        print(f"  Genre: {book.genre}")
        print(f"  Pages: {book.pages}")
        print(f"  Age: {book.age} years")
        print()
    
    # Demonstrate encapsulation and methods
    print("=== LIBRARY MANAGEMENT ===")
    print(f"Total books in library: {library.get_total_books()}")
    
    # Borrow a book
    if deep_work.borrow_book():
        print(f"'{deep_work.title}' has been borrowed")
    else:
        print(f"'{deep_work.title}' is already borrowed")
    
    # Try to borrow again
    if deep_work.borrow_book():
        print(f"'{deep_work.title}' has been borrowed")
    else:
        print(f"'{deep_work.title}' is already borrowed - cannot borrow again")
    
    # Return the book
    deep_work.return_book()
    print(f"'{deep_work.title}' has been returned")
    
    # Add reviews and ratings
    deep_work.add_review("Great book on productivity!", 4.5)
    deep_work.add_review("Changed my work habits", 4.8)
    print(f"Average rating for '{deep_work.title}': {deep_work.get_average_rating():.1f}/5")
    
    # Find books by author
    print("\n=== FINDING BOOKS BY AUTHOR ===")
    fiction_books = library.find_books_by_genre("Fiction")
    for book in fiction_books:
        print(f"Fiction book: {book.title}")

if __name__ == "__main__":
    main()