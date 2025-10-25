"""
Book class for the Library Catalog System
Represents a book with all necessary attributes for library management
"""

from datetime import datetime, timedelta
from typing import List, Optional


class Book:
    def __init__(self, isbn: str, title: str, author: str, genre: str, 
                 publication_year: int, total_copies: int = 1):
        """
        Initialize a book with basic information
        
        Args:
            isbn (str): International Standard Book Number
            title (str): Book title
            author (str): Book author
            genre (str): Book genre/category
            publication_year (int): Year of publication
            total_copies (int): Total number of copies available
        """
        self.isbn = isbn
        self.title = title
        self.author = author
        self.genre = genre
        self.publication_year = publication_year
        self.total_copies = total_copies
        self.available_copies = total_copies
        self.borrowed_copies = 0
        self.reservations = []  # List of user reservations
        self.borrow_records = []  # List of current borrowings
        
    def is_available(self) -> bool:
        """Check if any copies are available for borrowing"""
        return self.available_copies > 0
    
    def can_reserve(self) -> bool:
        """Check if book can be reserved (available or has reservations)"""
        return self.available_copies > 0 or len(self.reservations) > 0
    
    def add_reservation(self, user_id: str) -> bool:
        """
        Add a reservation for the book
        
        Args:
            user_id (str): ID of the user making the reservation
            
        Returns:
            bool: True if reservation was added successfully
        """
        if user_id in [res['user_id'] for res in self.reservations]:
            return False  # User already has a reservation
        
        reservation = {
            'user_id': user_id,
            'reservation_date': datetime.now(),
            'expiry_date': datetime.now() + timedelta(days=7)  # 7-day reservation
        }
        self.reservations.append(reservation)
        return True
    
    def remove_reservation(self, user_id: str) -> bool:
        """
        Remove a reservation for the book
        
        Args:
            user_id (str): ID of the user removing the reservation
            
        Returns:
            bool: True if reservation was removed successfully
        """
        for i, res in enumerate(self.reservations):
            if res['user_id'] == user_id:
                del self.reservations[i]
                return True
        return False
    
    def borrow_book(self, user_id: str) -> bool:
        """
        Borrow a book (check out)
        
        Args:
            user_id (str): ID of the user borrowing the book
            
        Returns:
            bool: True if book was borrowed successfully
        """
        if not self.is_available():
            return False
        
        # Check if user has a reservation
        has_reservation = any(res['user_id'] == user_id for res in self.reservations)
        
        # If no available copies and user has reservation, remove reservation
        if has_reservation:
            self.remove_reservation(user_id)
        
        # Create borrow record
        borrow_record = {
            'user_id': user_id,
            'borrow_date': datetime.now(),
            'due_date': datetime.now() + timedelta(days=14)  # 14-day loan period
        }
        
        self.borrow_records.append(borrow_record)
        self.available_copies -= 1
        self.borrowed_copies += 1
        
        return True
    
    def return_book(self, user_id: str) -> bool:
        """
        Return a book (check in)
        
        Args:
            user_id (str): ID of the user returning the book
            
        Returns:
            bool: True if book was returned successfully
        """
        for i, record in enumerate(self.borrow_records):
            if record['user_id'] == user_id:
                del self.borrow_records[i]
                self.available_copies += 1
                self.borrowed_copies -= 1
                return True
        return False
    
    def get_overdue_books(self) -> List[dict]:
        """Get list of overdue borrowings"""
        overdue = []
        current_time = datetime.now()
        
        for record in self.borrow_records:
            if record['due_date'] < current_time:
                overdue.append({
                    'user_id': record['user_id'],
                    'due_date': record['due_date'],
                    'days_overdue': (current_time - record['due_date']).days
                })
        
        return overdue
    
    def get_status(self) -> dict:
        """Get comprehensive status of the book"""
        return {
            'isbn': self.isbn,
            'title': self.title,
            'author': self.author,
            'genre': self.genre,
            'publication_year': self.publication_year,
            'total_copies': self.total_copies,
            'available_copies': self.available_copies,
            'borrowed_copies': self.borrowed_copies,
            'is_available': self.is_available(),
            'reservation_count': len(self.reservations),
            'overdue_count': len(self.get_overdue_books())
        }
    
    def __str__(self) -> str:
        """String representation of the book"""
        return f"Book(ISBN: {self.isbn}, Title: {self.title}, Author: {self.author})"
    
    def __repr__(self) -> str:
        """Detailed string representation"""
        return (f"Book(isbn='{self.isbn}', title='{self.title}', "
                f"author='{self.author}', available={self.available_copies}/{self.total_copies})")

