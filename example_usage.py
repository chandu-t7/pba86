"""
Simple usage examples for the Library Catalog System
Demonstrates basic operations without the full demonstration
"""

from book import Book
from library_catalog import LibraryCatalog


def basic_usage_example():
    """Basic usage example for the library catalog system"""
    print("=== Basic Library Catalog Usage Example ===\n")
    
    # Create a new library catalog
    catalog = LibraryCatalog(initial_capacity=20)
    
    # Create some books
    books = [
        Book("978-0-13-468599-1", "Clean Code", "Robert C. Martin", "Programming", 2008, 3),
        Book("978-0-13-235088-4", "Clean Architecture", "Robert C. Martin", "Programming", 2017, 2),
        Book("978-0-321-35668-0", "Effective Java", "Joshua Bloch", "Programming", 2017, 4),
        Book("978-0-13-468599-2", "Design Patterns", "Gang of Four", "Programming", 1994, 2),
        Book("978-0-13-235088-5", "To Kill a Mockingbird", "Harper Lee", "Fiction", 1960, 3),
    ]
    
    # Add books to catalog
    print("1. Adding books to catalog:")
    for book in books:
        success = catalog.add_book(book)
        print(f"   Added '{book.title}' - {'Success' if success else 'Failed'}")
    
    print(f"\n   Total books in catalog: {len(catalog)}")
    
    # Search for books
    print("\n2. Searching for books:")
    
    # Search by title
    clean_books = catalog.search_books("Clean", "title")
    print(f"   Books with 'Clean' in title: {len(clean_books)} found")
    for book in clean_books:
        print(f"     - {book.title} by {book.author}")
    
    # Search by author
    martin_books = catalog.search_books("Robert C. Martin", "author")
    print(f"\n   Books by Robert C. Martin: {len(martin_books)} found")
    for book in martin_books:
        print(f"     - {book.title} ({book.genre})")
    
    # Search by genre
    prog_books = catalog.search_books("Programming", "genre")
    print(f"\n   Programming books: {len(prog_books)} found")
    for book in prog_books:
        print(f"     - {book.title} by {book.author}")
    
    # Borrowing and returning
    print("\n3. Borrowing and returning books:")
    
    # Borrow some books
    borrow_attempts = [
        ("978-0-13-468599-1", "user001"),  # Clean Code
        ("978-0-13-235088-4", "user002"),  # Clean Architecture
        ("978-0-321-35668-0", "user003"),  # Effective Java
    ]
    
    for isbn, user_id in borrow_attempts:
        success = catalog.borrow_book(isbn, user_id)
        book = catalog.find_book_by_isbn(isbn)
        print(f"   User {user_id} borrowing '{book.title}': {'Success' if success else 'Failed'}")
    
    # Show availability
    print("\n   Current availability:")
    for book in books[:3]:  # Show first 3 books
        status = book.get_status()
        print(f"     {book.title}: {status['available_copies']}/{status['total_copies']} available")
    
    # Return a book
    print("\n   Returning a book:")
    return_success = catalog.return_book("978-0-13-468599-1", "user001")
    book = catalog.find_book_by_isbn("978-0-13-468599-1")
    print(f"     User user001 returning '{book.title}': {'Success' if return_success else 'Failed'}")
    
    # Show final availability
    print("\n   Final availability:")
    for book in books[:3]:
        status = book.get_status()
        print(f"     {book.title}: {status['available_copies']}/{status['total_copies']} available")
    
    # Show catalog statistics
    print("\n4. Catalog statistics:")
    stats = catalog.get_catalog_statistics()
    print(f"   Total books: {stats['total_books']}")
    print(f"   Total copies: {stats['total_copies']}")
    print(f"   Available copies: {stats['available_copies']}")
    print(f"   Borrowed copies: {stats['borrowed_copies']}")
    print(f"   Load factor: {stats['load_factor']:.2f}")
    print(f"   Collision rate: {stats['collision_rate']:.2f}")


def reservation_example():
    """Example demonstrating the reservation system"""
    print("\n\n=== Reservation System Example ===\n")
    
    catalog = LibraryCatalog()
    
    # Create a book with limited copies
    book = Book("978-0-13-468599-1", "Clean Code", "Robert C. Martin", "Programming", 2008, 2)
    catalog.add_book(book)
    
    print("1. Book status:")
    status = book.get_status()
    print(f"   Title: {book.title}")
    print(f"   Available copies: {status['available_copies']}/{status['total_copies']}")
    
    # Borrow all copies
    print("\n2. Borrowing all copies:")
    for i in range(book.total_copies):
        success = catalog.borrow_book(book.isbn, f"user{i+1}")
        print(f"   User user{i+1}: {'Success' if success else 'Failed'}")
    
    # Show book is now unavailable
    print("\n3. Book status after borrowing:")
    status = book.get_status()
    print(f"   Available copies: {status['available_copies']}/{status['total_copies']}")
    print(f"   Can reserve: {book.can_reserve()}")
    
    # Make reservations
    print("\n4. Making reservations:")
    reservation_users = ["reserve001", "reserve002", "reserve003"]
    
    for user_id in reservation_users:
        success = catalog.reserve_book(book.isbn, user_id)
        print(f"   User {user_id}: {'Success' if success else 'Failed'}")
    
    # Show reservation status
    print("\n5. Reservation status:")
    status = book.get_status()
    print(f"   Total reservations: {status['reservation_count']}")
    print(f"   Reservations: {[res['user_id'] for res in book.reservations]}")
    
    # Return a book (should fulfill first reservation)
    print("\n6. Returning a book (fulfills first reservation):")
    return_success = catalog.return_book(book.isbn, "user1")
    print(f"   Return successful: {return_success}")
    
    # Show updated status
    status = book.get_status()
    print(f"   Available copies: {status['available_copies']}")
    print(f"   Remaining reservations: {status['reservation_count']}")


def collision_demonstration():
    """Demonstrate separate chaining collision handling"""
    print("\n\n=== Collision Handling Demonstration ===\n")
    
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
    
    print("1. Adding books to small hash table (capacity=5):")
    for book in collision_books:
        success = catalog.add_book(book)
        print(f"   Added {book.title}: {'Success' if success else 'Failed'}")
    
    # Show chain distribution
    print("\n2. Chain distribution:")
    chain_dist = catalog.get_chain_distribution()
    for i, length in enumerate(chain_dist):
        if length > 0:
            print(f"   Chain {i}: {length} book(s)")
    
    # Show collision statistics
    print("\n3. Collision statistics:")
    stats = catalog.get_catalog_statistics()
    print(f"   Table capacity: {stats['table_capacity']}")
    print(f"   Number of books: {stats['total_books']}")
    print(f"   Non-empty chains: {stats['non_empty_chains']}")
    print(f"   Max chain length: {stats['max_chain_length']}")
    print(f"   Average chain length: {stats['avg_chain_length']:.2f}")
    print(f"   Collision rate: {stats['collision_rate']:.2f}")
    
    # Verify all books are findable
    print("\n4. Verifying all books are findable:")
    for book in collision_books:
        found = catalog.find_book_by_isbn(book.isbn)
        print(f"   {book.title}: {'Found' if found else 'Not found'}")


def main():
    """Run all examples"""
    try:
        basic_usage_example()
        reservation_example()
        collision_demonstration()
        
        print("\n\n" + "=" * 60)
        print("ALL EXAMPLES COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nError during examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

