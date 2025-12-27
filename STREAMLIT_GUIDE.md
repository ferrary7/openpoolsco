# Streamlit Web App Guide

## 🚀 Quick Start

### 1. Install Dependencies (if not already done)

```bash
pip install -r requirements.txt
```

This will install:
- pandas
- openpyxl
- google-generativeai
- python-dotenv
- streamlit

### 2. Ensure .env File Exists

Make sure you have a `.env` file with your Google API key:
```
GOOGLE_API_KEY=your_api_key_here
```

### 3. Run the Streamlit App

```bash
streamlit run app.py
```

The app will automatically open in your default web browser at `http://localhost:8501`

## 📱 Using the Web App

### Main Features

#### 1. 🏡 Property Matcher (Main Page)

**Two Input Methods:**

**Option A: Natural Language (Recommended)**
- Simply describe your requirements in the text area
- Example: "I need a 3 BHK in North Bangalore near Manyata Tech Park, budget 1.5-2 crores, modern amenities"
- The AI will understand and extract your requirements

**Option B: Structured Form**
- Fill out specific fields:
  - Budget range (min/max)
  - Property type
  - Purpose
  - Regions
  - Areas
  - Status preference
  - Required amenities

**Process:**
1. Enter your name (optional)
2. Choose input method
3. Provide your requirements
4. Select number of results (1-10)
5. Click "Find Matching Properties"

**Results Display:**

The app shows 4 tabs:

**Tab 1: 🏘️ Matched Properties**
- Property cards with all details
- Match score (%)
- Expandable match analysis
  - What matches ✅
  - What doesn't match ⚠️
  - Explanation 💡

**Tab 2: 💬 Sales Pitch**
- AI-generated personalized sales pitch
- References your specific requirements
- Highlights relevant property features
- Option to generate individual property pitches

**Tab 3: 📊 Comparison**
- Side-by-side property comparison table
- AI-generated comparative analysis
- Helps understand trade-offs

**Tab 4: 📥 Export**
- Download JSON report (complete data)
- Download CSV comparison (spreadsheet)
- Download TXT report (readable format)

#### 2. 📊 Browse All Properties

- View all 82 properties in the database
- Filter by:
  - Region (North, South, East, West)
  - Location (Whitefield, Thanisandra, etc.)
  - Status (Ready to Move, Under Construction)
- Interactive table with sorting
- Click any property to view full details

#### 3. ℹ️ Help & Examples

Three tabs:
- **How to Use**: Step-by-step guide
- **Examples**: Sample customer inputs
- **FAQ**: Frequently asked questions

## 🎨 App Features

### Visual Design
- Clean, professional interface
- Color-coded match scores
- Property cards with organized information
- Responsive layout (works on desktop and mobile)

### Interactive Elements
- Real-time filtering in Browse page
- Expandable sections for detailed info
- Tabbed navigation for organized content
- Download buttons for easy export

### AI Integration
- Natural language understanding
- Intelligent property matching
- Personalized sales pitches
- Comparative analysis generation

## 📊 Understanding Results

### Match Score Colors
- **Green (85-100%)**: Excellent match
- **Blue (70-84%)**: Very good match
- **Orange (55-69%)**: Good match
- **Red (20-54%)**: Fair/Weak match

### Property Card Information
Each card shows:
- Project name and developer
- Location and region
- Property type
- Price per sqft
- Status (ready to move/under construction)
- Amenities
- Nearby developments
- Payment plans
- RERA registration

### Match Analysis Sections
- ✅ **What Matches**: Requirements that are met
- ⚠️ **What Doesn't Match**: Requirements not met
- 💡 **Explanation**: Why this property fits (or doesn't)

## 💾 Export Options

### JSON Report
- Complete data in structured format
- Includes all property details
- Match scores and criteria
- Timestamp and customer info
- Best for: Further processing, CRM integration

### CSV Comparison
- Spreadsheet format
- Easy to open in Excel
- Quick comparison of top properties
- Best for: Sharing with team, presentations

### TXT Report
- Human-readable format
- Clean, formatted text
- Property summaries
- Best for: Emailing to customers, printing

## 🔧 Advanced Usage

### Running on Different Port
```bash
streamlit run app.py --server.port 8502
```

### Running on Network
To access from other devices on your network:
```bash
streamlit run app.py --server.address 0.0.0.0
```

### Customizing Number of Results
- Use the slider in the app (1-10 properties)
- Default is 5 properties

### Clearing Cache
If you update the property data:
```
Press 'C' in the browser or restart the app
```

## 🎯 Best Practices

### For Best Matches
1. **Be Specific**: Include budget, location, type, purpose
2. **Mention Priorities**: "Location is critical" or "Budget is flexible"
3. **Add Context**: Your profession, family size, special needs
4. **Use Natural Language**: No need for keywords, just describe naturally

### For Accurate Results
1. **Budget**: Specify in Lakhs or Crores
2. **Location**: Use actual area names from Bangalore
3. **Type**: Be clear about BHK, villa, or plot
4. **Purpose**: Mention self-use, investment, or rental

## 🐛 Troubleshooting

### App Won't Start
```bash
# Check if streamlit is installed
pip list | grep streamlit

# Reinstall if needed
pip install streamlit --upgrade
```

### API Key Error
- Check `.env` file exists
- Verify `GOOGLE_API_KEY` is set correctly
- Ensure no extra spaces or quotes

### Slow Loading
- Normal for AI processing (20-60 seconds)
- Larger number of results takes longer
- Depends on internet connection (API calls)

### No Properties Found
- Check if search criteria is too specific
- Try broader location (region vs specific area)
- Adjust budget range
- Remove some amenity requirements

## 📱 Mobile Usage

The app is responsive and works on mobile devices:
- Portrait and landscape modes
- Touch-friendly interface
- Scrollable tables
- Collapsible sections

## 🎓 Tips & Tricks

### Quick Searches
Use the Natural Language input with short descriptions:
- "3 BHK North Bangalore 1.5 Cr"
- "Plot near airport 80 lakhs"
- "Investment property rental income"

### Compare Multiple Scenarios
- Run searches with different criteria
- Download results for each
- Compare offline

### Share Results
- Export to JSON/CSV/TXT
- Email to customers
- Share via messaging apps
- Present in meetings

## 📞 Support

For issues or questions:
- Check the Help & Examples page in the app
- Review the FAQ section
- Refer to README.md for detailed documentation

---

## 🎉 Quick Examples

### Example 1: Basic Search
1. Go to Property Matcher
2. Enter: "3 BHK North Bangalore 1.5 crores"
3. Click Find Matching Properties
4. Review results in 4 tabs

### Example 2: Detailed Search
1. Select "Structured Form"
2. Fill in:
   - Budget: 80-120 lakhs
   - Type: 2 BHK
   - Region: East Bangalore
   - Purpose: Investment
3. Click Find Matching Properties

### Example 3: Browse and Filter
1. Go to Browse All Properties
2. Select filters:
   - Region: North Bangalore
   - Status: Ready to Move
3. View filtered results
4. Click any property for details

---

**Enjoy using the Bangalore Real Estate AI Property Matcher! 🏠**
