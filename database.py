import sqlite3
import json
from datetime import datetime

class Database:
    def __init__(self, db_path='housing.db'):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database with listings table"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS listings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source TEXT NOT NULL,
                address TEXT NOT NULL,
                price INTEGER NOT NULL,
                bedrooms INTEGER NOT NULL,
                bathrooms REAL NOT NULL,
                sqft INTEGER,
                link TEXT,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(source, address, price)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_listing(self, listing):
        """Save a listing to the database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO listings 
                (source, address, price, bedrooms, bathrooms, sqft, link, description)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                listing.get('source', ''),
                listing.get('address', ''),
                listing.get('price', 0),
                listing.get('bedrooms', 0),
                listing.get('bathrooms', 0),
                listing.get('sqft', 0),
                listing.get('link', ''),
                listing.get('description', '')
            ))
            
            conn.commit()
            return True
            
        except Exception as e:
            print(f"Error saving listing: {e}")
            return False
        finally:
            conn.close()
    
    def get_listings(self, location='', max_price=None, min_bedrooms=None, max_bedrooms=None):
        """Get listings from database with optional filters"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Build query with filters
        query = "SELECT * FROM listings WHERE 1=1"
        params = []
        
        if location:
            query += " AND address LIKE ?"
            params.append(f"%{location}%")
        
        if max_price:
            query += " AND price <= ?"
            params.append(max_price)
        
        if min_bedrooms:
            query += " AND bedrooms >= ?"
            params.append(min_bedrooms)
        
        if max_bedrooms:
            query += " AND bedrooms <= ?"
            params.append(max_bedrooms)
        
        query += " ORDER BY created_at DESC"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        
        # Convert to list of dictionaries
        listings = []
        for row in rows:
            listing = {
                'id': row[0],
                'source': row[1],
                'address': row[2],
                'price': row[3],
                'bedrooms': row[4],
                'bathrooms': row[5],
                'sqft': row[6],
                'link': row[7],
                'description': row[8],
                'created_at': row[9]
            }
            listings.append(listing)
        
        conn.close()
        return listings
    
    def get_listing_by_id(self, listing_id):
        """Get a specific listing by ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM listings WHERE id = ?", (listing_id,))
        row = cursor.fetchone()
        
        if row:
            listing = {
                'id': row[0],
                'source': row[1],
                'address': row[2],
                'price': row[3],
                'bedrooms': row[4],
                'bathrooms': row[5],
                'sqft': row[6],
                'link': row[7],
                'description': row[8],
                'created_at': row[9]
            }
            conn.close()
            return listing
        
        conn.close()
        return None
    
    def delete_old_listings(self, days=7):
        """Delete listings older than specified days"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            DELETE FROM listings 
            WHERE created_at < datetime('now', '-{} days')
        '''.format(days))
        
        deleted_count = cursor.rowcount
        conn.commit()
        conn.close()
        
        return deleted_count
