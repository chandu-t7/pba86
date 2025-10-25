# Library Catalog System with Separate Chaining

A comprehensive library catalog system implemented using separate chaining hash table to handle ISBN collisions efficiently. This system provides book search, availability tracking, and reservation management capabilities.

## Features

### Core Functionality
- **Separate Chaining Hash Table**: Efficient collision handling for ISBN-based indexing
- **Book Management**: Add, search, and manage books with multiple copies
- **Availability Tracking**: Real-time tracking of book availability
- **Reservation System**: Queue-based reservation management
- **Borrowing System**: Check-out and check-in functionality
- **Search Capabilities**: Search by title, author, genre, or ISBN

### Advanced Features
- **Automatic Resizing**: Dynamic hash table resizing based on load factor
- **Collision Statistics**: Detailed analysis of hash table performance
- **Overdue Tracking**: Monitor overdue books and borrowers
- **Comprehensive Reporting**: Detailed catalog statistics and analytics

## System Architecture

### Hash Table Implementation
- **Hash Function**: SHA-256 based hashing for ISBN distribution
- **Collision Resolution**: Separate chaining with linked lists
- **Load Factor Management**: Automatic resizing at 75% capacity
- **Performance Monitoring**: Real-time collision and performance metrics

### Data Structures

#### Book Class
```python
class Book:
    - isbn: str                    # Unique identifier
    - title: str                   # Book title
    - author: str                  # Book author
    - genre: str                   # Book category
    - publication_year: int        # Year of publication
    - total_copies: int            # Total copies owned
    - available_copies: int        # Currently available copies
    - borrowed_copies: int        # Currently borrowed copies
    - reservations: List[dict]     # Queue of reservations
    - borrow_records: List[dict]  # Current borrowings
```

#### LibraryCatalog Class
```python
class LibraryCatalog:
    - capacity: int                # Hash table capacity
    - size: int                    # Number of books
    - table: List[List[Book]]     # Hash table with chains
    - load_factor_threshold: float # Resize threshold
```

## Installation and Setup

### Prerequisites
- Python 3.7 or higher
- No external dependencies required

### Quick Start
```bash
# Clone or download the files
# Run the demonstration
python demo.py
```

## Usage Examples

### Basic Operations

#### 1. Creating a Library Catalog
```python
from library_catalog import LibraryCatalog
from book import Book

# Create catalog with initial capacity
catalog = LibraryCatalog(initial_capacity=100)

# Add books to catalog
book1 = Book("978-0-13-468599-1", "Clean Code", "Robert C. Martin", "Programming", 2008, 3)
catalog.add_book(book1)
```

#### 2. Searching for Books
```python
# Search by title
clean_books = catalog.search_books("Clean Code", "title")

# Search by author
martin_books = catalog.search_books("Robert C. Martin", "author")

# Search by genre
prog_books = catalog.search_books("Programming", "genre")

# Search by ISBN
book = catalog.find_book_by_isbn("978-0-13-468599-1")
```

#### 3. Borrowing and Returning Books
```python
# Borrow a book
success = catalog.borrow_book("978-0-13-468599-1", "user123")

# Return a book
success = catalog.return_book("978-0-13-468599-1", "user123")
```

#### 4. Reservation System
```python
# Reserve a book
success = catalog.reserve_book("978-0-13-468599-1", "user456")

# Cancel reservation
success = catalog.cancel_reservation("978-0-13-468599-1", "user456")
```

### Advanced Operations

#### 1. Getting Catalog Statistics
```python
stats = catalog.get_catalog_statistics()
print(f"Total books: {stats['total_books']}")
print(f"Available copies: {stats['available_copies']}")
print(f"Load factor: {stats['load_factor']:.2f}")
print(f"Collision rate: {stats['collision_rate']:.2f}")
```

#### 2. Monitoring Overdue Books
```python
overdue_books = catalog.get_overdue_books()
for record in overdue_books:
    print(f"Book: {record['book'].title}")
    print(f"User: {record['user_id']}")
    print(f"Days overdue: {record['days_overdue']}")
```

#### 3. Genre and Author Filtering
```python
# Get all programming books
prog_books = catalog.get_books_by_genre("Programming")

# Get all books by specific author
author_books = catalog.get_books_by_author("Robert C. Martin")
```

## Separate Chaining Implementation

### Hash Function
The system uses SHA-256 hashing for ISBN distribution:
```python
def _hash_function(self, isbn: str) -> int:
    clean_isbn = ''.join(filter(str.isdigit, isbn))
    hash_object = hashlib.sha256(clean_isbn.encode())
    hash_hex = hash_object.hexdigest()
    hash_int = int(hash_hex, 16)
    return hash_int % self.capacity
```

### Collision Handling
When multiple ISBNs hash to the same index, they are stored in a linked list (chain):
```python
# Each table entry is a list (chain) of books
self.table = [[] for _ in range(self.capacity)]

# Books with same hash are appended to the chain
index = self._hash_function(book.isbn)
self.table[index].append(book)
```

### Automatic Resizing
The hash table automatically resizes when the load factor exceeds 75%:
```python
if self.size >= self.capacity * self.load_factor_threshold:
    self._resize_table()  # Double capacity and rehash all entries
```

## Performance Characteristics

### Time Complexity
- **Insertion**: O(1) average, O(n) worst case
- **Search**: O(1) average, O(n) worst case
- **Deletion**: O(1) average, O(n) worst case

### Space Complexity
- **Storage**: O(n) where n is the number of books
- **Hash Table**: O(m) where m is the table capacity

### Load Factor Management
- **Optimal Range**: 0.5 to 0.75
- **Resize Trigger**: 75% capacity
- **Resize Factor**: 2x capacity increase

## Testing and Validation

### Running the Demonstration
```bash
python demo.py
```

The demonstration includes:
1. **Basic Operations**: Adding books and collision handling
2. **Search Functionality**: Various search methods
3. **Borrowing System**: Check-out and check-in operations
4. **Reservation System**: Queue-based reservations
5. **Collision Analysis**: Hash table performance metrics
6. **Advanced Features**: Statistics and reporting

### Expected Output
The demonstration will show:
- Hash table collision statistics
- Book search results
- Borrowing and returning operations
- Reservation queue management
- Performance metrics and load factors

## File Structure

```
library-catalog-system/
├── book.py              # Book class implementation
├── library_catalog.py   # LibraryCatalog class with hash table
├── demo.py             # Comprehensive demonstration
└── README.md           # This documentation
```

## Key Benefits

### 1. Efficient Collision Handling
- Separate chaining ensures no data loss during collisions
- O(1) average case performance for all operations
- Automatic load balancing through resizing

### 2. Comprehensive Book Management
- Multiple copy support for popular books
- Real-time availability tracking
- Queue-based reservation system

### 3. Advanced Search Capabilities
- Multiple search criteria (title, author, genre, ISBN)
- Flexible search options
- Fast retrieval using hash table indexing

### 4. Scalability
- Dynamic resizing based on load factor
- Efficient memory usage
- Performance monitoring and optimization

## Use Cases

### Academic Libraries
- Manage textbook collections
- Track multiple copies of required readings
- Handle course reserve materials

### Public Libraries
- Manage diverse book collections
- Track popular book availability
- Handle reservation queues

### Corporate Libraries
- Manage technical documentation
- Track reference materials
- Handle employee book borrowing

## Future Enhancements

### Potential Improvements
1. **Database Integration**: Persistent storage with SQLite/PostgreSQL
2. **User Management**: User accounts and borrowing history
3. **Fine System**: Overdue book fine calculation
4. **Reporting**: Advanced analytics and reporting
5. **Web Interface**: REST API and web frontend
6. **Mobile Support**: Mobile app integration

### Performance Optimizations
1. **Caching**: Frequently accessed book information
2. **Indexing**: Additional indexes for common searches
3. **Compression**: Efficient storage of book metadata
4. **Parallel Processing**: Concurrent operations support

## Conclusion

This Library Catalog System provides a robust, efficient solution for managing book collections using separate chaining hash tables. The system handles ISBN collisions gracefully while providing comprehensive book management features including search, borrowing, and reservation capabilities.

The implementation demonstrates best practices in hash table design, collision resolution, and system architecture, making it suitable for both educational purposes and real-world library management applications.

