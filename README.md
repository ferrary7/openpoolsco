# Bangalore Real Estate AI Property Matcher

AI-powered property matching and sales pitch generation system for Bangalore real estate using Google Gemini 2.5 Flash.

## Features

- **Natural Language Understanding**: Customers describe needs in their own words
- **Smart Property Matching**: AI scores and ranks 82 properties
- **Personalized Sales Pitches**: Auto-generated recommendations
- **Transparent Matching**: Clear explanations of matches and mismatches
- **Web Interface**: Beautiful Streamlit app for easy use
- **Export Options**: Download results as JSON, CSV, or TXT

## Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Create .env file with your API key
echo "GOOGLE_API_KEY=your_key_here" > .env
```

### Run the Web App (Recommended)

```bash
streamlit run app.py
```

Or use the launcher:
```bash
# Windows
run_app.bat
```

### Run Command Line Interface

```bash
# Interactive mode
python main.py

# Direct command
python main.py "3 BHK in North Bangalore, budget 1.5-2 crores"
```

## Project Structure

```
op.co/
├── app.py                      # Streamlit web application
├── main.py                     # CLI application
├── gemini.py                   # Centralized Gemini API module
├── property_loader.py          # Property data management
├── customer_profile.py         # Customer requirement handling
├── property_matcher.py         # AI matching engine
├── sales_pitch_generator.py   # Sales pitch creation
├── banglore_pools.xlsx         # Property database (82 properties)
├── .env                        # API key configuration
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── STREAMLIT_GUIDE.md          # Detailed web app guide
```

## How It Works

1. **Customer Input**: Natural language or structured form
2. **AI Parsing**: Gemini extracts structured requirements
3. **Pre-filtering**: Apply hard constraints (region, status, etc.)
4. **AI Scoring**: Each property scored 0-100% based on fit
5. **Ranking**: Properties sorted by match score
6. **Pitch Generation**: Personalized recommendations created

## Property Database

- **Total Properties**: 82
- **Locations**: All regions of Bangalore
- **Types**: 2/3/4 BHK Apartments, Villas, Plots
- **Price Range**: ₹4,500 - ₹17,000 per sqft
- **Status**: Ready to Move and Under Construction

## Example Usage

### Web App
1. Run `streamlit run app.py`
2. Enter: "3 BHK near Manyata Tech Park, budget 1.5-2 Cr, modern amenities"
3. View matched properties with scores
4. Read personalized sales pitch
5. Download reports

### CLI
```bash
python main.py
# Then enter your requirements when prompted
```

## Configuration

### API Key
Create `.env` file:
```
GOOGLE_API_KEY=your_gemini_api_key
```

### Adjust Results Count
In `app.py` or `main.py`:
```python
matches = matcher.match_properties(profile, top_n=5)  # Change 5 to desired number
```

### Change Minimum Match Score
In `property_matcher.py`:
```python
if match.match_score > 20:  # Adjust threshold
```

## Code Architecture

### Centralized API Module (`gemini.py`)
All Gemini API interactions go through this module:
- `parse_customer_requirements()` - Parse natural language
- `score_property()` - Score properties
- `generate_sales_pitch()` - Generate pitches
- `generate_comparison_pitch()` - Generate comparisons

Benefits:
- Single source of truth for API calls
- Easier to update/maintain
- Consistent error handling
- Reusable functions

### Property Matching (`property_matcher.py`)
- Pre-filters properties by region, location, status
- Uses AI to score each property 0-100%
- Returns ranked matches with explanations

### Sales Pitch Generation (`sales_pitch_generator.py`)
- Creates personalized recommendations
- Generates individual property pitches
- Produces comparative analyses

## Match Score Interpretation

- **90-100%**: Excellent match - all requirements met
- **75-89%**: Very good match - most requirements met
- **60-74%**: Good match - several requirements met
- **45-59%**: Fair match - basic requirements met
- **30-44%**: Weak match - few requirements met
- **0-29%**: Poor match - very few requirements met

## Output

### Console/Web Display
- Property cards with match scores
- Detailed property information
- Match analysis (what matches/doesn't match)
- Personalized sales pitch
- Property comparison

### Exported Reports (in `output/` folder)
- **JSON**: Complete data structure
- **CSV**: Spreadsheet-friendly comparison
- **TXT**: Human-readable report

## Requirements

- Python 3.8+
- pandas
- openpyxl
- google-genai
- python-dotenv
- streamlit

## Troubleshooting

**Import Error**
```bash
# Make sure google-genai is installed in your environment
pip install google-genai
```

**No Matches Found**
- Try broader search criteria
- Check location names match database
- Adjust budget range

**API Errors**
- Verify GOOGLE_API_KEY in .env
- Check API key has Gemini access
- Ensure API quota available

## Documentation

- **README.md** (this file) - Overview and quick start
- **STREAMLIT_GUIDE.md** - Detailed web app guide

## Support

For issues or questions, open an issue on GitHub.

---

**Built with Google Gemini 2.5 Flash**
