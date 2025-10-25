"""
Library Catalog System with Separate Chaining Hash Table
Handles ISBN collisions using separate chaining technique
"""

from typing import List, Optional, Dict, Any
from book import Book
import hashlib


class LibraryCatalog:
    def __init__(self, initial_capacity: int = 100):
        """
        Initialize the library catalog with a hash table using separate chaining
        
        Args:
            initial_capacity (int): Initial size of the hash table
        """
        self.capacity = initial_capacity
        self.size = 0
        self.table = [[] for _ in range(self.capacity)]
        self.load_factor_threshold = 0.75
        
    def _hash_function(self, isbn: str) -> int:
        """
        Hash function for ISBN using SHA-256 and modulo operation
        
        Args:
            isbn (str): ISBN to hash
            
        Returns:
            int: Hash index
        """
        # Remove any non-digit characters from ISBN
        clean_isbn = ''.join(filter(str.isdigit, isbn))
        
        # Use SHA-256 for better distribution
        hash_object = hashlib.sha256(clean_isbn.encode())
        hash_hex = hash_object.hexdigest()
        
        # Convert to integer and get modulo
        hash_int = int(hash_hex, 16)
        return hash_int % self.capacity
    
    def _resize_table(self):
        """Resize the hash table when load factor exceeds threshold"""
        old_table = self.table
        old_capacity = self.capacity
        
        # Double the capacity
        self.capacity *= 2
        self.table = [[] for _ in range(self.capacity)]
        self.size = 0
        
        # Rehash all existing entries
        for chain in old_table:
            for book in chain:
                self._insert_book_internal(book)
    
    def _insert_book_internal(self, book: Book):
        """Internal method to insert book without triggering resize"""
        index = self._hash_function(book.isbn)
        self.table[index].append(book)
        self.size += 1
    
    def add_book(self, book: Book) -> bool:
        """
        Add a book to the catalog
        
        Args:
            book (Book): Book object to add
            
        Returns:
            bool: True if book was added successfully
        """
        # Check if book already exists
        if self.find_book_by_isbn(book.isbn):
            return False
        
        # Check load factor and resize if necessary
        if self.size >= self.capacity * self.load_factor_threshold:
            self._resize_table()
        
        # Insert the book
        self._insert_book_internal(book)
        return True
    
    def find_book_by_isbn(self, isbn: str) -> Optional[Book]:
        """
        Find a book by its ISBN using separate chaining
        
        Args:
            isbn (str): ISBN to search for
            
        Returns:
            Optional[Book]: Book object if found, None otherwise
        """
        index = self._hash_function(isbn)
        chain = self.table[index]
        
        for book in chain:
            if book.isbn == isbn:
                return book
        
        return None
    
    def search_books(self, query: str, search_type: str = "all") -> List[Book]:
        """
        Search for books by various criteria
        
        Args:
            query (str): Search query
            search_type (str): Type of search ("title", "author", "genre", "all")
            
        Returns:
            List[Book]: List of matching books
        """
        results = []
        query_lower = query.lower()
        
        for chain in self.table:
            for book in chain:
                match = False
                
                if search_type in ["title", "all"]:
                    if query_lower in book.title.lower():
                        match = True
                
                if search_type in ["author", "all"]:
                    if query_lower in book.author.lower():
                        match = True
                
                if search_type in ["genre", "all"]:
                    if query_lower in book.genre.lower():
                        match = True
                
                if search_type == "isbn":
                    if query_lower in book.isbn.lower():
                        match = True
                
                if match and book not in results:
                    results.append(book)
        
        return results
    
    def get_available_books(self) -> List[Book]:
        """Get all books that are currently available"""
        available = []
        
        for chain in self.table:
            for book in chain:
                if book.is_available():
                    available.append(book)
        
        return available
    
    def get_overdue_books(self) -> List[Dict[str, Any]]:
        """Get all overdue books across the catalog"""
        overdue_books = []
        
        for chain in self.table:
            for book in chain:
                overdue_records = book.get_overdue_books()
                for record in overdue_records:
                    overdue_books.append({
                        'book': book,
                        'user_id': record['user_id'],
                        'due_date': record['due_date'],
                        'days_overdue': record['days_overdue']
                    })
        
        return overdue_books
    
    def get_books_by_genre(self, genre: str) -> List[Book]:
        """Get all books in a specific genre"""
        books = []
        genre_lower = genre.lower()
        
        for chain in self.table:
            for book in chain:
                if genre_lower in book.genre.lower():
                    books.append(book)
        
        return books
    
    def get_books_by_author(self, author: str) -> List[Book]:
        """Get all books by a specific author"""
        books = []
        author_lower = author.lower()
        
        for chain in self.table:
            for book in chain:
                if author_lower in book.author.lower():
                    books.append(book)
        
        return books
    
    def borrow_book(self, isbn: str, user_id: str) -> bool:
        """
        Borrow a book by ISBN
        
        Args:
            isbn (str): ISBN of the book to borrow
            user_id (str): ID of the user borrowing the book
            
        Returns:
            bool: True if book was borrowed successfully
        """
        book = self.find_book_by_isbn(isbn)
        if book:
            return book.borrow_book(user_id)
        return False
    
    def return_book(self, isbn: str, user_id: str) -> bool:
        """
        Return a book by ISBN
        
        Args:
            isbn (str): ISBN of the book to return
            user_id (str): ID of the user returning the book
            
        Returns:
            bool: True if book was returned successfully
        """
        book = self.find_book_by_isbn(isbn)
        if book:
            return book.return_book(user_id)
        return False
    
    def reserve_book(self, isbn: str, user_id: str) -> bool:
        """
        Reserve a book by ISBN
        
        Args:
            isbn (str): ISBN of the book to reserve
            user_id (str): ID of the user reserving the book
            
        Returns:
            bool: True if book was reserved successfully
        """
        book = self.find_book_by_isbn(isbn)
        if book:
            return book.add_reservation(user_id)
        return False
    
    def cancel_reservation(self, isbn: str, user_id: str) -> bool:
        """
        Cancel a book reservation by ISBN
        
        Args:
            isbn (str): ISBN of the book to cancel reservation for
            user_id (str): ID of the user canceling the reservation
            
        Returns:
            bool: True if reservation was canceled successfully
        """
        book = self.find_book_by_isbn(isbn)
        if book:
            return book.remove_reservation(user_id)
        return False
    
    def get_catalog_statistics(self) -> Dict[str, Any]:
        """Get comprehensive statistics about the catalog"""
        total_books = 0
        total_copies = 0
        available_copies = 0
        borrowed_copies = 0
        total_reservations = 0
        total_overdue = 0
        
        # Calculate chain lengths for collision analysis
        chain_lengths = []
        non_empty_chains = 0
        
        for chain in self.table:
            chain_length = len(chain)
            chain_lengths.append(chain_length)
            
            if chain_length > 0:
                non_empty_chains += 1
                total_books += chain_length
                
                for book in chain:
                    total_copies += book.total_copies
                    available_copies += book.available_copies
                    borrowed_copies += book.borrowed_copies
                    total_reservations += len(book.reservations)
                    total_overdue += len(book.get_overdue_books())
        
        # Calculate collision statistics
        max_chain_length = max(chain_lengths) if chain_lengths else 0
        avg_chain_length = sum(chain_lengths) / len(chain_lengths) if chain_lengths else 0
        collision_rate = (non_empty_chains - self.size) / max(self.size, 1) if self.size > 0 else 0
        
        return {
            'total_books': total_books,
            'total_copies': total_copies,
            'available_copies': available_copies,
            'borrowed_copies': borrowed_copies,
            'total_reservations': total_reservations,
            'total_overdue': total_overdue,
            'catalog_size': self.size,
            'table_capacity': self.capacity,
            'load_factor': self.size / self.capacity,
            'non_empty_chains': non_empty_chains,
            'max_chain_length': max_chain_length,
            'avg_chain_length': avg_chain_length,
            'collision_rate': collision_rate
        }
    
    def get_chain_distribution(self) -> List[int]:
        """Get the distribution of chain lengths for collision analysis"""
        return [len(chain) for chain in self.table]
    
    def display_catalog(self, limit: int = 50) -> None:
        """Display catalog contents (limited for readability)"""
        print(f"\n=== Library Catalog (Showing first {limit} books) ===")
        print(f"Total books: {self.size}")
        print(f"Table capacity: {self.capacity}")
        print(f"Load factor: {self.size / self.capacity:.2f}")
        print("-" * 80)
        
        count = 0
        for i, chain in enumerate(self.table):
            if chain and count < limit:
                print(f"Chain {i}: {len(chain)} book(s)")
                for book in chain:
                    if count < limit:
                        print(f"  {book}")
                        count += 1
                    else:
                        break
        
        if count >= limit:
            print(f"... and {self.size - limit} more books")
    
    def __len__(self) -> int:
        """Return the number of books in the catalog"""
        return self.size
    
    def __contains__(self, isbn: str) -> bool:
        """Check if a book with given ISBN exists in the catalog"""
        return self.find_book_by_isbn(isbn) is not None

