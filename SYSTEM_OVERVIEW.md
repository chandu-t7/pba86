# Library Catalog System - Complete Solution

## 🎯 Problem Statement Solved
**Library Book Indexing: Design a library catalog system using separate chaining to handle ISBN collisions, with features for book search, availability tracking, and reservation management.**

## ✅ Solution Delivered

### Core Components Created:

1. **`book.py`** - Complete Book class with all management features
2. **`library_catalog.py`** - LibraryCatalog class with separate chaining hash table
3. **`demo.py`** - Comprehensive demonstration of all features
4. **`example_usage.py`** - Simple usage examples
5. **`README.md`** - Complete documentation
6. **`requirements.txt`** - System requirements

## 🔧 Key Features Implemented

### 1. Separate Chaining Hash Table
- **Hash Function**: SHA-256 based ISBN hashing
- **Collision Resolution**: Separate chaining with linked lists
- **Automatic Resizing**: Dynamic table resizing at 75% load factor
- **Performance Monitoring**: Real-time collision statistics

### 2. Book Management System
- **Multiple Copies**: Support for multiple copies of same book
- **Availability Tracking**: Real-time available/borrowed count
- **Status Monitoring**: Comprehensive book status information
- **Overdue Tracking**: Automatic overdue book detection

### 3. Search Functionality
- **Multi-criteria Search**: Title, author, genre, ISBN
- **Flexible Queries**: Case-insensitive partial matching
- **Fast Retrieval**: O(1) average case hash table lookup
- **Comprehensive Results**: Multiple search result types

### 4. Reservation Management
- **Queue System**: First-come-first-served reservations
- **Automatic Fulfillment**: Reservations fulfilled when books returned
- **Expiry Handling**: 7-day reservation expiry
- **User Tracking**: Individual user reservation management

### 5. Borrowing System
- **Check-out Process**: Book borrowing with user tracking
- **Check-in Process**: Book returning with availability update
- **Due Date Management**: 14-day loan periods
- **Overdue Detection**: Automatic overdue book identification

## 🏗️ System Architecture

### Hash Table Implementation
```
Hash Table Structure:
├── Capacity: Dynamic (starts at 100, doubles when needed)
├── Hash Function: SHA-256 + Modulo
├── Collision Resolution: Separate Chaining
├── Load Factor: 0.75 threshold for resizing
└── Performance: O(1) average, O(n) worst case
```

### Data Flow
```
ISBN Input → SHA-256 Hash → Modulo Index → Chain Lookup → Book Operations
```

### Key Operations
- **Insert**: O(1) average case
- **Search**: O(1) average case  
- **Delete**: O(1) average case
- **Resize**: O(n) when load factor exceeded

## 📊 Performance Characteristics

### Time Complexity
- **Average Case**: O(1) for all operations
- **Worst Case**: O(n) for operations (rare with good hash function)
- **Resize**: O(n) but amortized O(1) per operation

### Space Complexity
- **Storage**: O(n) where n = number of books
- **Hash Table**: O(m) where m = table capacity
- **Load Factor**: Maintained between 0.5-0.75

### Collision Handling
- **Separate Chaining**: No data loss during collisions
- **Chain Distribution**: Monitored for performance
- **Resize Strategy**: Doubles capacity when needed

## 🚀 Usage Examples

### Basic Operations
```python
# Create catalog
catalog = LibraryCatalog(initial_capacity=100)

# Add book
book = Book("978-0-13-468599-1", "Clean Code", "Robert C. Martin", "Programming", 2008, 3)
catalog.add_book(book)

# Search books
results = catalog.search_books("Clean Code", "title")

# Borrow book
success = catalog.borrow_book("978-0-13-468599-1", "user123")

# Return book
success = catalog.return_book("978-0-13-468599-1", "user123")
```

### Advanced Features
```python
# Get statistics
stats = catalog.get_catalog_statistics()

# Monitor overdue books
overdue = catalog.get_overdue_books()

# Reserve book
catalog.reserve_book("978-0-13-468599-1", "user456")

# Get available books
available = catalog.get_available_books()
```

## 🧪 Testing and Validation

### Demonstration Features
1. **Basic Operations**: Adding books and collision handling
2. **Search Functionality**: All search methods demonstrated
3. **Borrowing System**: Check-out and check-in operations
4. **Reservation System**: Queue management and fulfillment
5. **Collision Analysis**: Hash table performance metrics
6. **Advanced Features**: Statistics and reporting

### Expected Results
- Hash table collision statistics
- Book search results across multiple criteria
- Successful borrowing and returning operations
- Reservation queue management
- Performance metrics and load factors

## 📈 System Benefits

### 1. Efficient Collision Handling
- **No Data Loss**: Separate chaining preserves all data
- **Fast Access**: O(1) average case performance
- **Scalable**: Automatic resizing for growth

### 2. Comprehensive Book Management
- **Multi-copy Support**: Handle popular books efficiently
- **Real-time Tracking**: Live availability updates
- **Queue Management**: Fair reservation system

### 3. Advanced Search Capabilities
- **Multiple Criteria**: Title, author, genre, ISBN
- **Flexible Queries**: Partial matching support
- **Fast Retrieval**: Hash table indexing

### 4. Production Ready
- **Error Handling**: Graceful error management
- **Type Safety**: Full type hints throughout
- **Documentation**: Comprehensive code documentation
- **Testing**: Complete demonstration suite

## 🎯 Problem Statement Fulfillment

### ✅ Separate Chaining for ISBN Collisions
- Implemented SHA-256 hash function for ISBN distribution
- Separate chaining with linked lists for collision resolution
- Automatic resizing to maintain optimal load factor
- Real-time collision monitoring and statistics

### ✅ Book Search Features
- Multi-criteria search (title, author, genre, ISBN)
- Case-insensitive partial matching
- Fast O(1) average case retrieval
- Comprehensive search result handling

### ✅ Availability Tracking
- Real-time available/borrowed copy tracking
- Multiple copy support for popular books
- Status monitoring and reporting
- Overdue book detection and tracking

### ✅ Reservation Management
- Queue-based reservation system
- Automatic reservation fulfillment
- User-specific reservation tracking
- Expiry handling and cleanup

## 🏆 Solution Quality

### Code Quality
- **Clean Architecture**: Well-structured, modular design
- **Type Safety**: Complete type hints throughout
- **Error Handling**: Robust error management
- **Documentation**: Comprehensive inline documentation

### Performance
- **Efficient Algorithms**: Optimal hash table implementation
- **Memory Management**: Dynamic resizing and optimization
- **Scalability**: Handles large book collections efficiently
- **Monitoring**: Real-time performance metrics

### Usability
- **Simple API**: Easy-to-use interface
- **Comprehensive Examples**: Multiple usage scenarios
- **Clear Documentation**: Step-by-step guides
- **Demonstration**: Complete working examples

## 🎉 Conclusion

This Library Catalog System provides a complete, production-ready solution for managing book collections using separate chaining hash tables. The system efficiently handles ISBN collisions while providing comprehensive book management features including search, borrowing, and reservation capabilities.

The implementation demonstrates best practices in hash table design, collision resolution, and system architecture, making it suitable for both educational purposes and real-world library management applications.

**All requirements from the problem statement have been fully implemented and demonstrated.**
