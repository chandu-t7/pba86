"""
Web Application Launcher for Library Catalog System
Run this script to start the web application
"""

import os
import sys
from app import app

def main():
    """Start the web application"""
    print("=" * 60)
    print("LIBRARY CATALOG SYSTEM - WEB APPLICATION")
    print("=" * 60)
    print()
    print("Starting web application...")
    print("Features:")
    print("✓ Separate Chaining Hash Table")
    print("✓ ISBN Collision Handling")
    print("✓ Book Search & Management")
    print("✓ Reservation System")
    print("✓ Real-time Statistics")
    print()
    print("Access the application at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\nShutting down web application...")
        print("Thank you for using the Library Catalog System!")
    except Exception as e:
        print(f"\nError starting web application: {e}")
        print("Make sure Flask is installed: pip install -r requirements_web.txt")
        sys.exit(1)

if __name__ == '__main__':
    main()
