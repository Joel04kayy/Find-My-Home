# Find My Home - Student Housing Search

A web scraper application designed to help university students find rental housing for their study semesters. The app searches across multiple housing websites and presents results in a clean, student-friendly interface.

## Features

- 🔍 **Multi-Platform Search**: Searches Zillow, Apartments.com, and other housing websites
- 🎯 **Student-Focused Filters**: Filter by price, bedrooms, location, and more
- 💾 **Data Persistence**: Saves search results to a local database
- 📱 **Responsive Design**: Works on desktop and mobile devices
- ⚡ **Real-time Search**: Live search results with loading indicators
- 🏠 **Detailed Listings**: Shows price, bedrooms, bathrooms, square footage, and more

## Installation

### Prerequisites

- Python 3.8 or higher
- Google Chrome browser (for web scraping)
- Git

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Find-My-Home
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:5000`

## Usage

### Basic Search

1. Enter your desired location (city, state, or university name)
2. Set your maximum budget
3. Choose bedroom requirements
4. Click "Search" to find housing options

### Advanced Features

- **Location Search**: Search by city, state, or university name
- **Price Filtering**: Set maximum monthly rent
- **Bedroom Range**: Specify minimum and maximum bedrooms
- **Source Filtering**: Results show which website each listing comes from
- **Direct Links**: Click "View Listing" to go directly to the original listing

## Project Structure

```
Find-My-Home/
├── app.py              # Flask web application
├── scraper.py          # Web scraping logic
├── database.py         # Database operations
├── config.py           # Configuration settings
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Main web interface
├── static/             # Static files (CSS, JS, images)
└── README.md           # This file
```

## Supported Websites

- **Zillow**: Comprehensive rental listings
- **Apartments.com**: Apartment-focused search
- **Rent.com**: Additional rental options
- **ApartmentList.com**: Student-friendly listings

## Technical Details

### Web Scraping

The application uses Selenium WebDriver with Chrome to scrape housing websites. This approach:
- Handles JavaScript-rendered content
- Bypasses basic anti-bot measures
- Provides reliable data extraction

### Database

Uses SQLite for data persistence with the following schema:
- `listings` table stores all found housing options
- Automatic deduplication based on source, address, and price
- Timestamp tracking for data freshness

### Security

- Headless browser operation
- Respectful request delays
- User-agent rotation
- No personal data collection

## Configuration

Edit `config.py` to customize:
- Maximum listings per source
- Request delays
- Supported websites
- Default search parameters

## Troubleshooting

### Common Issues

1. **Chrome Driver Issues**
   - Ensure Google Chrome is installed
   - The app automatically downloads the correct ChromeDriver

2. **No Results Found**
   - Try different location names
   - Adjust price range
   - Check internet connection

3. **Scraping Errors**
   - Some websites may block automated requests
   - Try again later or adjust search parameters

### Performance Tips

- Use specific location names for better results
- Set reasonable price ranges
- The app limits results to prevent overwhelming responses

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Legal Notice

This application is for educational purposes. Please respect the terms of service of the websites being scraped. The developers are not responsible for any misuse of this tool.

## License

MIT License - see LICENSE file for details

## Support

For issues and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the code comments for technical details

---

**Built for students, by students** 🎓
