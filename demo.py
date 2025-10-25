"""
Comprehensive demonstration of the Library Catalog System
Shows all features including separate chaining, collision handling, and management functions
"""

from book import Book
from library_catalog import LibraryCatalog
from datetime import datetime
import random
import string


def generate_sample_books():
    """Generate sample books for demonstration"""
    sample_books = [
        Book("978-0-13-468599-1", "Clean Code", "Robert C. Martin", "Programming", 2008, 3),
        Book("978-0-13-235088-4", "Clean Architecture", "Robert C. Martin", "Programming", 2017, 2),
        Book("978-0-321-35668-0", "Effective Java", "Joshua Bloch", "Programming", 2017, 4),
        Book("978-0-13-468599-2", "Design Patterns", "Gang of Four", "Programming", 1994, 2),
        Book("978-0-13-235088-5", "Refactoring", "Martin Fowler", "Programming", 2018, 3),
        Book("978-0-321-35668-1", "The Pragmatic Programmer", "David Thomas", "Programming", 1999, 2),
        Book("978-0-13-468599-3", "Introduction to Algorithms", "Thomas H. Cormen", "Computer Science", 2009, 5),
        Book("978-0-13-235088-6", "Database System Concepts", "Abraham Silberschatz", "Computer Science", 2019, 3),
        Book("978-0-321-35668-2", "Operating System Concepts", "Abraham Silberschatz", "Computer Science", 2018, 4),
        Book("978-0-13-468599-4", "Computer Networks", "Andrew Tanenbaum", "Computer Science", 2010, 2),
        Book("978-0-13-235088-7", "To Kill a Mockingbird", "Harper Lee", "Fiction", 1960, 3),
        Book("978-0-321-35668-3", "1984", "George Orwell", "Fiction", 1949, 4),
        Book("978-0-13-468599-5", "Pride and Prejudice", "Jane Austen", "Fiction", 1813, 2),
        Book("978-0-13-235088-8", "The Great Gatsby", "F. Scott Fitzgerald", "Fiction", 1925, 3),
        Book("978-0-321-35668-4", "Dune", "Frank Herbert", "Science Fiction", 1965, 2),
    ]
    return sample_books


def demonstrate_basic_operations():
    """Demonstrate basic catalog operations"""
    print("=" * 80)
    print("LIBRARY CATALOG SYSTEM DEMONSTRATION")
    print("=" * 80)
    
    # Create catalog with small capacity to demonstrate collisions
    catalog = LibraryCatalog(initial_capacity=10)
    sample_books = generate_sample_books()
    
    print("\n1. ADDING BOOKS TO CATALOG")
    print("-" * 40)
    
    for book in sample_books:
        success = catalog.add_book(book)
        print(f"Added: {book.title} - {'Success' if success else 'Failed'}")
    
    print(f"\nTotal books in catalog: {len(catalog)}")
    
    # Display catalog statistics
    stats = catalog.get_catalog_statistics()
    print(f"\nCatalog Statistics:")
    print(f"  Total books: {stats['total_books']}")
    print(f"  Total copies: {stats['total_copies']}")
    print(f"  Available copies: {stats['available_copies']}")
    print(f"  Load factor: {stats['load_factor']:.2f}")
    print(f"  Max chain length: {stats['max_chain_length']}")
    print(f"  Average chain length: {stats['avg_chain_length']:.2f}")
    print(f"  Collision rate: {stats['collision_rate']:.2f}")


def demonstrate_search_functionality():
    """Demonstrate search capabilities"""
    print("\n\n2. SEARCH FUNCTIONALITY")
    print("-" * 40)
    
    catalog = LibraryCatalog(initial_capacity=10)
    sample_books = generate_sample_books()
    
    # Add books
    for book in sample_books:
        catalog.add_book(book)
    
    # Search by title
    print("\nSearching for books with 'Clean' in title:")
    clean_books = catalog.search_books("Clean", "title")
    for book in clean_books:
        print(f"  - {book.title} by {book.author}")
    
    # Search by author
    print("\nSearching for books by 'Robert C. Martin':")
    martin_books = catalog.search_books("Robert C. Martin", "author")
    for book in martin_books:
        print(f"  - {book.title} ({book.genre})")
    
    # Search by genre
    print("\nSearching for Programming books:")
    prog_books = catalog.search_books("Programming", "genre")
    for book in prog_books:
        print(f"  - {book.title} by {book.author}")
    
    # Search by ISBN
    print("\nSearching for ISBN '978-0-13-468599-1':")
    isbn_book = catalog.search_books("978-0-13-468599-1", "isbn")
    for book in isbn_books:
        print(f"  - {book.title} by {book.author}")


def demonstrate_borrowing_system():
    """Demonstrate book borrowing and returning"""
    print("\n\n3. BORROWING AND RETURNING SYSTEM")
    print("-" * 40)
    
    catalog = LibraryCatalog()
    sample_books = generate_sample_books()
    
    # Add books
    for book in sample_books:
        catalog.add_book(book)
    
    # Demonstrate borrowing
    print("\nBorrowing books:")
    users = ["user001", "user002", "user003", "user004", "user005"]
    
    # Borrow some books
    borrow_attempts = [
        ("978-0-13-468599-1", "user001"),  # Clean Code
        ("978-0-13-235088-4", "user002"),  # Clean Architecture
        ("978-0-321-35668-0", "user003"),  # Effective Java
        ("978-0-13-468599-1", "user004"),  # Another copy of Clean Code
        ("978-0-13-468599-1", "user005"),  # Third copy of Clean Code
    ]
    
    for isbn, user_id in borrow_attempts:
        success = catalog.borrow_book(isbn, user_id)
        book = catalog.find_book_by_isbn(isbn)
        print(f"  User {user_id} borrowing {book.title}: {'Success' if success else 'Failed'}")
    
    # Show availability
    print("\nCurrent book availability:")
    for book in sample_books[:5]:  # Show first 5 books
        status = book.get_status()
        print(f"  {book.title}: {status['available_copies']}/{status['total_copies']} available")
    
    # Demonstrate returning
    print("\nReturning books:")
    return_attempts = [
        ("978-0-13-468599-1", "user001"),
        ("978-0-13-235088-4", "user002"),
    ]
    
    for isbn, user_id in return_attempts:
        success = catalog.return_book(isbn, user_id)
        book = catalog.find_book_by_isbn(isbn)
        print(f"  User {user_id} returning {book.title}: {'Success' if success else 'Failed'}")


def demonstrate_reservation_system():
    """Demonstrate book reservation system"""
    print("\n\n4. RESERVATION SYSTEM")
    print("-" * 40)
    
    catalog = LibraryCatalog()
    sample_books = generate_sample_books()
    
    # Add books
    for book in sample_books:
        catalog.add_book(book)
    
    # Borrow all copies of a book
    book_isbn = "978-0-13-468599-1"  # Clean Code (3 copies)
    book = catalog.find_book_by_isbn(book_isbn)
    
    print(f"\nBorrowing all copies of '{book.title}':")
    for i in range(book.total_copies):
        success = catalog.borrow_book(book_isbn, f"user{i+1}")
        print(f"  User user{i+1}: {'Success' if success else 'Failed'}")
    
    # Show book is now unavailable
    print(f"\nBook status after borrowing all copies:")
    status = book.get_status()
    print(f"  Available: {status['available_copies']}/{status['total_copies']}")
    print(f"  Can reserve: {book.can_reserve()}")
    
    # Make reservations
    print(f"\nMaking reservations:")
    reservation_users = ["reserve001", "reserve002", "reserve003"]
    
    for user_id in reservation_users:
        success = catalog.reserve_book(book_isbn, user_id)
        print(f"  User {user_id} reserving: {'Success' if success else 'Failed'}")
    
    # Show reservation status
    print(f"\nReservation status:")
    status = book.get_status()
    print(f"  Total reservations: {status['reservation_count']}")
    print(f"  Reservations: {[res['user_id'] for res in book.reservations]}")
    
    # Return a book and show reservation fulfillment
    print(f"\nReturning a book (should fulfill first reservation):")
    return_success = catalog.return_book(book_isbn, "user1")
    print(f"  Return successful: {return_success}")
    
    # Show updated status
    status = book.get_status()
    print(f"  Available copies: {status['available_copies']}")
    print(f"  Remaining reservations: {status['reservation_count']}")


def demonstrate_collision_handling():
    """Demonstrate separate chaining collision handling"""
    print("\n\n5. SEPARATE CHAINING COLLISION HANDLING")
    print("-" * 40)
    
    # Create a small catalog to force collisions
    catalog = LibraryCatalog(initial_capacity=5)
    
    # Add books that might cause collisions
    collision_books = [
        Book("1234567890", "Book A", "Author A", "Genre A", 2020, 1),
        Book("2345678901", "Book B", "Author B", "Genre B", 2021, 1),
        Book("3456789012", "Book C", "Author C", "Genre C", 2022, 1),
        Book("4567890123", "Book D", "Author D", "Genre D", 2023, 1),
        Book("5678901234", "Book E", "Author E", "Genre E", 2024, 1),
        Book("6789012345", "Book F", "Author F", "Genre F", 2025, 1),
    ]
    
    print("Adding books to small hash table (capacity=5) to demonstrate collisions:")
    for book in collision_books:
        success = catalog.add_book(book)
        print(f"  Added {book.title}: {'Success' if success else 'Failed'}")
    
    # Show chain distribution
    print(f"\nChain distribution:")
    chain_dist = catalog.get_chain_distribution()
    for i, length in enumerate(chain_dist):
        if length > 0:
            print(f"  Chain {i}: {length} book(s)")
    
    # Show collision statistics
    stats = catalog.get_catalog_statistics()
    print(f"\nCollision Statistics:")
    print(f"  Table capacity: {stats['table_capacity']}")
    print(f"  Number of books: {stats['total_books']}")
    print(f"  Non-empty chains: {stats['non_empty_chains']}")
    print(f"  Max chain length: {stats['max_chain_length']}")
    print(f"  Average chain length: {stats['avg_chain_length']:.2f}")
    print(f"  Collision rate: {stats['collision_rate']:.2f}")
    
    # Demonstrate that all books are still findable despite collisions
    print(f"\nVerifying all books are findable despite collisions:")
    for book in collision_books:
        found = catalog.find_book_by_isbn(book.isbn)
        print(f"  {book.title}: {'Found' if found else 'Not found'}")


def demonstrate_advanced_features():
    """Demonstrate advanced catalog features"""
    print("\n\n6. ADVANCED FEATURES")
    print("-" * 40)
    
    catalog = LibraryCatalog()
    sample_books = generate_sample_books()
    
    # Add books
    for book in sample_books:
        catalog.add_book(book)
    
    # Show available books
    print("\nCurrently available books:")
    available = catalog.get_available_books()
    for book in available[:5]:  # Show first 5
        print(f"  - {book.title} by {book.author}")
    
    # Show books by genre
    print("\nProgramming books:")
    prog_books = catalog.get_books_by_genre("Programming")
    for book in prog_books:
        print(f"  - {book.title} by {book.author}")
    
    # Show books by author
    print("\nBooks by Robert C. Martin:")
    martin_books = catalog.get_books_by_author("Robert C. Martin")
    for book in martin_books:
        print(f"  - {book.title} ({book.genre})")
    
    # Show catalog statistics
    print(f"\nFinal Catalog Statistics:")
    stats = catalog.get_catalog_statistics()
    for key, value in stats.items():
        if isinstance(value, float):
            print(f"  {key}: {value:.2f}")
        else:
            print(f"  {key}: {value}")


def main():
    """Run the complete demonstration"""
    try:
        demonstrate_basic_operations()
        demonstrate_search_functionality()
        demonstrate_borrowing_system()
        demonstrate_reservation_system()
        demonstrate_collision_handling()
        demonstrate_advanced_features()
        
        print("\n\n" + "=" * 80)
        print("DEMONSTRATION COMPLETED SUCCESSFULLY!")
        print("=" * 80)
        print("\nThe Library Catalog System demonstrates:")
        print("✓ Separate chaining hash table implementation")
        print("✓ ISBN collision handling")
        print("✓ Book search functionality (title, author, genre, ISBN)")
        print("✓ Availability tracking")
        print("✓ Reservation management")
        print("✓ Borrowing and returning system")
        print("✓ Comprehensive statistics and monitoring")
        
    except Exception as e:
        print(f"\nError during demonstration: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

