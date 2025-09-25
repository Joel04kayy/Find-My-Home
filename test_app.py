#!/usr/bin/env python3
"""
Simple test script for Find My Home application
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import Database
from scraper import HousingScraper

def test_database():
    """Test database functionality"""
    print("Testing database...")
    
    db = Database('test_housing.db')
    
    # Test saving a listing
    test_listing = {
        'source': 'Test Source',
        'address': '123 Test St, Test City, TS 12345',
        'price': 1500,
        'bedrooms': 2,
        'bathrooms': 1.5,
        'sqft': 1000,
        'link': 'https://example.com',
        'description': 'Test listing for verification'
    }
    
    result = db.save_listing(test_listing)
    print(f"✓ Database save test: {'PASSED' if result else 'FAILED'}")
    
    # Test retrieving listings
    listings = db.get_listings()
    print(f"✓ Database retrieve test: {'PASSED' if len(listings) > 0 else 'FAILED'}")
    
    # Clean up test database
    os.remove('test_housing.db')
    print("✓ Database test completed")

def test_scraper():
    """Test scraper functionality (basic test without actual scraping)"""
    print("\nTesting scraper...")
    
    scraper = HousingScraper()
    
    # Test price extraction
    test_prices = ["$1,500/month", "$2,000", "1500", "N/A"]
    for price_text in test_prices:
        extracted = scraper.extract_price(price_text)
        print(f"✓ Price extraction '{price_text}' -> {extracted}")
    
    # Test bedroom extraction
    test_details = ["2 bed 1 bath", "3 beds, 2 baths", "1 bed • 1 bath"]
    for details in test_details:
        bedrooms = scraper.extract_bedrooms(details)
        print(f"✓ Bedroom extraction '{details}' -> {bedrooms}")
    
    print("✓ Scraper test completed")

def test_imports():
    """Test that all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import flask
        print("✓ Flask import: PASSED")
    except ImportError as e:
        print(f"✗ Flask import: FAILED - {e}")
    
    try:
        import requests
        print("✓ Requests import: PASSED")
    except ImportError as e:
        print(f"✗ Requests import: FAILED - {e}")
    
    try:
        import bs4
        print("✓ BeautifulSoup import: PASSED")
    except ImportError as e:
        print(f"✗ BeautifulSoup import: FAILED - {e}")
    
    try:
        import selenium
        print("✓ Selenium import: PASSED")
    except ImportError as e:
        print(f"✗ Selenium import: FAILED - {e}")
    
    print("✓ Import test completed")

if __name__ == "__main__":
    print("Find My Home - Application Test")
    print("=" * 40)
    
    test_imports()
    test_database()
    test_scraper()
    
    print("\n" + "=" * 40)
    print("Test completed! Check for any FAILED tests above.")
    print("\nTo run the application:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Run the app: python app.py")
    print("3. Open browser: http://localhost:5000")
