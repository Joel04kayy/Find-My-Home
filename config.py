import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'housing.db'
    
    # Scraping settings
    MAX_LISTINGS_PER_SOURCE = 20
    REQUEST_DELAY = 2  # seconds between requests
    HEADLESS_BROWSER = True
    
    # Supported housing websites
    SUPPORTED_SOURCES = [
        'Zillow',
        'Apartments.com',
        'Rent.com',
        'ApartmentList.com'
    ]
    
    # Default search parameters
    DEFAULT_MAX_PRICE = 2000
    DEFAULT_MIN_BEDROOMS = 1
    DEFAULT_MAX_BEDROOMS = 4
