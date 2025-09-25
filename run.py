#!/usr/bin/env python3
"""
Startup script for Find My Home application
"""

import os
import sys
import webbrowser
import time
from threading import Timer

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)
    webbrowser.open('http://localhost:5000')

def main():
    print("🏠 Find My Home - Student Housing Search")
    print("=" * 50)
    print("Starting the application...")
    print("The web interface will open automatically in your browser.")
    print("If it doesn't open, go to: http://localhost:5000")
    print("Press Ctrl+C to stop the application")
    print("=" * 50)
    
    # Open browser in a separate thread
    Timer(1, open_browser).start()
    
    # Import and run the Flask app
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\nApplication stopped by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError starting application: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")
        sys.exit(1)

if __name__ == "__main__":
    main()
