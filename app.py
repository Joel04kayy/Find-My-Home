from flask import Flask, render_template, request, jsonify
from scraper import HousingScraper
from database import Database
import json

app = Flask(__name__)
db = Database()
scraper = HousingScraper()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    data = request.get_json()
    location = data.get('location', '')
    max_price = data.get('max_price', 2000)
    min_bedrooms = data.get('min_bedrooms', 1)
    max_bedrooms = data.get('max_bedrooms', 4)
    
    # Scrape housing data
    listings = scraper.scrape_housing(location, max_price, min_bedrooms, max_bedrooms)
    
    # Save to database
    for listing in listings:
        db.save_listing(listing)
    
    return jsonify(listings)

@app.route('/listings')
def get_listings():
    location = request.args.get('location', '')
    max_price = request.args.get('max_price', type=int)
    min_bedrooms = request.args.get('min_bedrooms', type=int)
    max_bedrooms = request.args.get('max_bedrooms', type=int)
    
    listings = db.get_listings(location, max_price, min_bedrooms, max_bedrooms)
    return jsonify(listings)

if __name__ == '__main__':
    app.run(debug=True)
