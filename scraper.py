import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import re
from urllib.parse import urlencode, quote

class HousingScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
    def setup_driver(self):
        """Setup Chrome driver with options"""
        chrome_options = Options()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        return driver
    
    def scrape_zillow(self, location, max_price, min_bedrooms, max_bedrooms):
        """Scrape Zillow for rental listings"""
        listings = []
        try:
            # Construct Zillow search URL
            base_url = "https://www.zillow.com/homes/for_rent/"
            params = {
                'searchQueryState': f'{{"pagination":{{}},"mapBounds":{{}},"isMapVisible":false,"filterState":{{"price":{{"min":0,"max":{max_price}}},"beds":{{"min":{min_bedrooms},"max":{max_bedrooms}}},"isListVisible":true}}'
            }
            
            url = f"{base_url}{quote(location)}/{params['searchQueryState']}"
            
            driver = self.setup_driver()
            driver.get(url)
            time.sleep(3)
            
            # Wait for listings to load
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="property-card"]'))
            )
            
            # Extract listing data
            property_cards = driver.find_elements(By.CSS_SELECTOR, '[data-testid="property-card"]')
            
            for card in property_cards[:20]:  # Limit to first 20 results
                try:
                    listing = self.extract_zillow_listing(card)
                    if listing:
                        listings.append(listing)
                except Exception as e:
                    print(f"Error extracting Zillow listing: {e}")
                    continue
            
            driver.quit()
            
        except Exception as e:
            print(f"Error scraping Zillow: {e}")
        
        return listings
    
    def extract_zillow_listing(self, card):
        """Extract data from a Zillow property card"""
        try:
            # Extract basic info
            address_elem = card.find_element(By.CSS_SELECTOR, '[data-testid="property-card-addr"]')
            address = address_elem.text if address_elem else "N/A"
            
            price_elem = card.find_element(By.CSS_SELECTOR, '[data-testid="property-card-price"]')
            price_text = price_elem.text if price_elem else "N/A"
            price = self.extract_price(price_text)
            
            # Extract bedrooms, bathrooms, sqft
            details_elem = card.find_element(By.CSS_SELECTOR, '[data-testid="property-card-details"]')
            details_text = details_elem.text if details_elem else ""
            
            bedrooms = self.extract_bedrooms(details_text)
            bathrooms = self.extract_bathrooms(details_text)
            sqft = self.extract_sqft(details_text)
            
            # Extract link
            link_elem = card.find_element(By.CSS_SELECTOR, 'a')
            link = link_elem.get_attribute('href') if link_elem else ""
            
            return {
                'source': 'Zillow',
                'address': address,
                'price': price,
                'bedrooms': bedrooms,
                'bathrooms': bathrooms,
                'sqft': sqft,
                'link': link,
                'description': details_text
            }
            
        except Exception as e:
            print(f"Error extracting Zillow listing data: {e}")
            return None
    
    def scrape_apartments_com(self, location, max_price, min_bedrooms, max_bedrooms):
        """Scrape Apartments.com for rental listings"""
        listings = []
        try:
            base_url = "https://www.apartments.com"
            search_url = f"{base_url}/{location.replace(' ', '-').lower()}/"
            
            driver = self.setup_driver()
            driver.get(search_url)
            time.sleep(3)
            
            # Apply filters
            self.apply_apartments_filters(driver, max_price, min_bedrooms, max_bedrooms)
            
            # Wait for results
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '.propertyCard'))
            )
            
            # Extract listings
            property_cards = driver.find_elements(By.CSS_SELECTOR, '.propertyCard')
            
            for card in property_cards[:20]:  # Limit to first 20 results
                try:
                    listing = self.extract_apartments_listing(card)
                    if listing:
                        listings.append(listing)
                except Exception as e:
                    print(f"Error extracting Apartments.com listing: {e}")
                    continue
            
            driver.quit()
            
        except Exception as e:
            print(f"Error scraping Apartments.com: {e}")
        
        return listings
    
    def apply_apartments_filters(self, driver, max_price, min_bedrooms, max_bedrooms):
        """Apply filters on Apartments.com"""
        try:
            # Click on filters button
            filter_button = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="filters-button"]'))
            )
            filter_button.click()
            time.sleep(1)
            
            # Set price range
            if max_price:
                price_input = driver.find_element(By.CSS_SELECTOR, 'input[data-testid="max-rent-input"]')
                price_input.clear()
                price_input.send_keys(str(max_price))
            
            # Set bedroom range
            if min_bedrooms:
                bedroom_select = driver.find_element(By.CSS_SELECTOR, 'select[data-testid="min-beds-select"]')
                bedroom_select.send_keys(str(min_bedrooms))
            
            # Apply filters
            apply_button = driver.find_element(By.CSS_SELECTOR, 'button[data-testid="apply-filters-button"]')
            apply_button.click()
            time.sleep(2)
            
        except Exception as e:
            print(f"Error applying Apartments.com filters: {e}")
    
    def extract_apartments_listing(self, card):
        """Extract data from an Apartments.com property card"""
        try:
            # Extract address
            address_elem = card.find_element(By.CSS_SELECTOR, '.propertyCard-address')
            address = address_elem.text if address_elem else "N/A"
            
            # Extract price
            price_elem = card.find_element(By.CSS_SELECTOR, '.propertyCard-rent')
            price_text = price_elem.text if price_elem else "N/A"
            price = self.extract_price(price_text)
            
            # Extract details
            details_elem = card.find_element(By.CSS_SELECTOR, '.propertyCard-details')
            details_text = details_elem.text if details_elem else ""
            
            bedrooms = self.extract_bedrooms(details_text)
            bathrooms = self.extract_bathrooms(details_text)
            sqft = self.extract_sqft(details_text)
            
            # Extract link
            link_elem = card.find_element(By.CSS_SELECTOR, 'a')
            link = link_elem.get_attribute('href') if link_elem else ""
            
            return {
                'source': 'Apartments.com',
                'address': address,
                'price': price,
                'bedrooms': bedrooms,
                'bathrooms': bathrooms,
                'sqft': sqft,
                'link': link,
                'description': details_text
            }
            
        except Exception as e:
            print(f"Error extracting Apartments.com listing data: {e}")
            return None
    
    def scrape_housing(self, location, max_price=2000, min_bedrooms=1, max_bedrooms=4):
        """Main method to scrape housing from multiple sources"""
        all_listings = []
        
        print(f"Scraping housing for {location}...")
        
        # Scrape from Zillow
        zillow_listings = self.scrape_zillow(location, max_price, min_bedrooms, max_bedrooms)
        all_listings.extend(zillow_listings)
        
        # Scrape from Apartments.com
        apartments_listings = self.scrape_apartments_com(location, max_price, min_bedrooms, max_bedrooms)
        all_listings.extend(apartments_listings)
        
        print(f"Found {len(all_listings)} total listings")
        return all_listings
    
    def extract_price(self, price_text):
        """Extract numeric price from text"""
        if not price_text or price_text == "N/A":
            return 0
        
        # Remove common price indicators and extract number
        price_text = re.sub(r'[^\d,]', '', price_text)
        price_text = price_text.replace(',', '')
        
        try:
            return int(price_text) if price_text else 0
        except ValueError:
            return 0
    
    def extract_bedrooms(self, details_text):
        """Extract number of bedrooms from details text"""
        if not details_text:
            return 0
        
        bedroom_match = re.search(r'(\d+)\s*bed', details_text, re.IGNORECASE)
        return int(bedroom_match.group(1)) if bedroom_match else 0
    
    def extract_bathrooms(self, details_text):
        """Extract number of bathrooms from details text"""
        if not details_text:
            return 0
        
        bathroom_match = re.search(r'(\d+(?:\.\d+)?)\s*bath', details_text, re.IGNORECASE)
        return float(bathroom_match.group(1)) if bathroom_match else 0
    
    def extract_sqft(self, details_text):
        """Extract square footage from details text"""
        if not details_text:
            return 0
        
        sqft_match = re.search(r'(\d+(?:,\d+)?)\s*sq\s*ft', details_text, re.IGNORECASE)
        if sqft_match:
            return int(sqft_match.group(1).replace(',', ''))
        return 0
