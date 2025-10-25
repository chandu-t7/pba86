"""
Flask Web Application for Library Catalog System
Provides web interface for the separate chaining hash table library system
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from datetime import datetime, timedelta
import json
import os
from book import Book
from library_catalog import LibraryCatalog

app = Flask(__name__)
app.secret_key = 'library_catalog_secret_key_2024'

# Global catalog instance
catalog = LibraryCatalog(initial_capacity=50)

# Sample data for demonstration
def initialize_sample_data():
    """Initialize the catalog with sample books"""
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
    
    for book in sample_books:
        catalog.add_book(book)

# Initialize sample data
initialize_sample_data()

@app.route('/')
def index():
    """Home page with catalog overview"""
    stats = catalog.get_catalog_statistics()
    return render_template('index.html', stats=stats)

@app.route('/books')
def books():
    """Display all books in the catalog"""
    all_books = []
    for chain in catalog.table:
        for book in chain:
            all_books.append(book.get_status())
    
    # Sort by title
    all_books.sort(key=lambda x: x['title'])
    
    return render_template('books.html', books=all_books)

@app.route('/search', methods=['GET', 'POST'])
def search():
    """Search books by various criteria"""
    if request.method == 'POST':
        query = request.form.get('query', '').strip()
        search_type = request.form.get('search_type', 'all')
        
        if query:
            results = catalog.search_books(query, search_type)
            book_results = [book.get_status() for book in results]
            return render_template('search_results.html', 
                                 books=book_results, 
                                 query=query, 
                                 search_type=search_type)
        return render_template('search.html')

    # Handle GET query parameters for navbar search
    query = request.args.get('q', '').strip()
    search_type = request.args.get('type', 'all')
    if query:
        results = catalog.search_books(query, search_type)
        book_results = [book.get_status() for book in results]
        return render_template('search_results.html', 
                             books=book_results, 
                             query=query, 
                             search_type=search_type)
    
    return render_template('search.html')

@app.route('/book/<isbn>')
def book_detail(isbn):
    """Display detailed information about a specific book"""
    book = catalog.find_book_by_isbn(isbn)
    if not book:
        flash('Book not found!', 'error')
        return redirect(url_for('books'))
    
    book_status = book.get_status()
    overdue_books = book.get_overdue_books()
    
    return render_template('book_detail.html', 
                         book=book_status, 
                         overdue=overdue_books)

@app.route('/borrow', methods=['POST'])
def borrow_book():
    """Borrow a book"""
    data = request.get_json()
    isbn = data.get('isbn')
    user_id = data.get('user_id', 'anonymous')
    
    if not isbn:
        return jsonify({'success': False, 'message': 'ISBN is required'})
    
    success = catalog.borrow_book(isbn, user_id)
    book = catalog.find_book_by_isbn(isbn)
    
    if success:
        return jsonify({
            'success': True, 
            'message': f'Successfully borrowed {book.title}',
            'book_status': book.get_status()
        })
    else:
        return jsonify({
            'success': False, 
            'message': f'Failed to borrow {book.title}. No copies available.'
        })

@app.route('/borrow_flow')
def borrow_flow():
    """Borrow a book and show due date and fine information"""
    isbn = request.args.get('isbn', '').strip()
    user_id = request.args.get('user_id', 'anonymous').strip()
    
    if not isbn:
        flash('ISBN is required', 'error')
        return redirect(url_for('books'))
    
    book = catalog.find_book_by_isbn(isbn)
    if not book:
        flash('Book not found', 'error')
        return redirect(url_for('books'))
    
    # Attempt to borrow if user doesn't already have a borrow record
    existing_record = None
    for record in book.borrow_records:
        if record['user_id'] == user_id:
            existing_record = record
            break
    
    message = None
    if existing_record is None:
        success = catalog.borrow_book(isbn, user_id)
        if not success:
            message = f"Failed to borrow {book.title}. No copies available."
        else:
            # Refresh to get the new record
            for record in book.borrow_records:
                if record['user_id'] == user_id:
                    existing_record = record
                    break
    
    # Prepare context for template
    borrow_date = existing_record['borrow_date'] if existing_record else None
    due_date = existing_record['due_date'] if existing_record else None
    now = datetime.now()
    is_overdue = False
    fine_amount = 0
    if due_date and now > due_date:
        is_overdue = True
        fine_amount = 100
    
    return render_template(
        'borrow_info.html',
        book=book.get_status(),
        user_id=user_id,
        borrow_date=borrow_date,
        due_date=due_date,
        is_overdue=is_overdue,
        fine_amount=fine_amount,
        message=message
    )

@app.route('/return', methods=['POST'])
def return_book():
    """Return a book"""
    data = request.get_json()
    isbn = data.get('isbn')
    user_id = data.get('user_id', 'anonymous')
    
    if not isbn:
        return jsonify({'success': False, 'message': 'ISBN is required'})
    
    success = catalog.return_book(isbn, user_id)
    book = catalog.find_book_by_isbn(isbn)
    
    if success:
        return jsonify({
            'success': True, 
            'message': f'Successfully returned {book.title}',
            'book_status': book.get_status()
        })
    else:
        return jsonify({
            'success': False, 
            'message': f'Failed to return {book.title}. Book not borrowed by this user.'
        })

@app.route('/reserve', methods=['POST'])
def reserve_book():
    """Reserve a book"""
    data = request.get_json()
    isbn = data.get('isbn')
    user_id = data.get('user_id', 'anonymous')
    
    if not isbn:
        return jsonify({'success': False, 'message': 'ISBN is required'})
    
    success = catalog.reserve_book(isbn, user_id)
    book = catalog.find_book_by_isbn(isbn)
    
    if success:
        return jsonify({
            'success': True, 
            'message': f'Successfully reserved {book.title}',
            'book_status': book.get_status()
        })
    else:
        return jsonify({
            'success': False, 
            'message': f'Failed to reserve {book.title}. Already reserved by this user.'
        })

@app.route('/cancel_reservation', methods=['POST'])
def cancel_reservation():
    """Cancel a book reservation"""
    data = request.get_json()
    isbn = data.get('isbn')
    user_id = data.get('user_id', 'anonymous')
    
    if not isbn:
        return jsonify({'success': False, 'message': 'ISBN is required'})
    
    success = catalog.cancel_reservation(isbn, user_id)
    book = catalog.find_book_by_isbn(isbn)
    
    if success:
        return jsonify({
            'success': True, 
            'message': f'Successfully canceled reservation for {book.title}',
            'book_status': book.get_status()
        })
    else:
        return jsonify({
            'success': False, 
            'message': f'Failed to cancel reservation for {book.title}. No reservation found.'
        })

@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    """Add a new book to the catalog"""
    if request.method == 'POST':
        isbn = request.form.get('isbn', '').strip()
        title = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        genre = request.form.get('genre', '').strip()
        publication_year = request.form.get('publication_year', '').strip()
        total_copies = request.form.get('total_copies', '1').strip()
        
        if not all([isbn, title, author, genre, publication_year]):
            flash('All fields except total copies are required!', 'error')
            return render_template('add_book.html')
        
        try:
            year = int(publication_year)
            copies = int(total_copies) if total_copies else 1
        except ValueError:
            flash('Publication year and total copies must be numbers!', 'error')
            return render_template('add_book.html')
        
        book = Book(isbn, title, author, genre, year, copies)
        success = catalog.add_book(book)
        
        if success:
            flash(f'Successfully added {title} to the catalog!', 'success')
            return redirect(url_for('book_detail', isbn=isbn))
        else:
            flash(f'Failed to add {title}. Book with ISBN {isbn} already exists!', 'error')
    
    return render_template('add_book.html')

@app.route('/statistics')
def statistics():
    """Display catalog statistics and hash table information"""
    stats = catalog.get_catalog_statistics()
    chain_dist = catalog.get_chain_distribution()
    
    # Create chain analysis
    chain_analysis = []
    for i, length in enumerate(chain_dist):
        if length > 0:
            chain_analysis.append({
                'index': i,
                'length': length,
                'books': [book.get_status() for book in catalog.table[i]]
            })
    
    return render_template('statistics.html', 
                         stats=stats, 
                         chain_analysis=chain_analysis)

@app.route('/overdue')
def overdue():
    """Display overdue books"""
    overdue_books = catalog.get_overdue_books()
    return render_template('overdue.html', overdue_books=overdue_books)

@app.route('/available')
def available():
    """Display available books"""
    available_books = catalog.get_available_books()
    book_statuses = [book.get_status() for book in available_books]
    return render_template('available.html', books=book_statuses)

@app.route('/api/book/<isbn>')
def api_book_status(isbn):
    """API endpoint to get book status"""
    book = catalog.find_book_by_isbn(isbn)
    if book:
        return jsonify(book.get_status())
    else:
        return jsonify({'error': 'Book not found'}), 404

@app.route('/api/search')
def api_search():
    """API endpoint for book search"""
    query = request.args.get('q', '').strip()
    search_type = request.args.get('type', 'all')
    
    if not query:
        return jsonify({'error': 'Query parameter is required'}), 400
    
    results = catalog.search_books(query, search_type)
    book_results = [book.get_status() for book in results]
    
    return jsonify({
        'query': query,
        'search_type': search_type,
        'results': book_results,
        'count': len(book_results)
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
