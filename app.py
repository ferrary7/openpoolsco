"""
Bangalore Real Estate Property Matching System - Streamlit App
Web interface for AI-powered property matching and sales pitch generation
"""

import streamlit as st
import json
import pandas as pd
from datetime import datetime
import os

from property_loader import PropertyLoader
from customer_profile import CustomerProfile
from property_matcher import PropertyMatcher, PropertyMatch
from sales_pitch_generator import SalesPitchGenerator


# Page configuration
st.set_page_config(
    page_title="openpools.in - Bangalore Real Estate",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .property-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin-bottom: 1rem;
    }
    .match-score {
        font-size: 2rem;
        font-weight: bold;
        color: #27ae60;
    }
    .criteria-match {
        color: #27ae60;
        font-weight: 500;
    }
    .criteria-no-match {
        color: #e74c3c;
        font-weight: 500;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
        border-radius: 5px;
        padding: 0.5rem 1rem;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_system():
    """Load and cache the property matching system"""
    loader = PropertyLoader()
    matcher = PropertyMatcher(loader)
    pitch_generator = SalesPitchGenerator()
    return loader, matcher, pitch_generator


def display_property_card(match: PropertyMatch, rank: int):
    """Display a property as a card with match details"""
    prop = match.property_data

    with st.container():
        st.markdown(f"""
        <div class="property-card">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <h3 style="color: #2c3e50; margin: 0;">#{rank}. {prop.get('Project Name', 'N/A')}</h3>
                <span class="match-score">{match.match_score}%</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"**Developer:** {prop.get('Developer', 'N/A')}")
            st.markdown(f"**Location:** {prop.get('Location', 'N/A')}, {prop.get('Region', 'N/A')}")
            st.markdown(f"**Type:** {prop.get('Project Type', 'N/A')}")
            st.markdown(f"**Price:** {prop.get('Price per sqft (Enriched)', 'N/A')} per sqft")
            st.markdown(f"**Status:** {prop.get('Project Status', 'N/A')}")

        with col2:
            st.markdown(f"**Amenities:** {prop.get('Key Amenities', 'N/A')}")
            st.markdown(f"**Nearby:** {prop.get('Nearby Developments', 'N/A')}")
            st.markdown(f"**Ideal For:** {prop.get('Ideal For', 'N/A')}")
            st.markdown(f"**Payment:** {prop.get('Payment Feasibility Plans', 'N/A')}")
            st.markdown(f"**RERA:** {prop.get('RERA Status (Enriched)', 'N/A')}")

        # Match analysis
        with st.expander("🔍 Match Analysis", expanded=False):
            if match.matching_criteria:
                st.markdown("**✅ What Matches:**")
                for criterion in match.matching_criteria:
                    st.markdown(f"- {criterion}")

            if match.non_matching_criteria:
                st.markdown("\n**⚠️ What Doesn't Match:**")
                for criterion in match.non_matching_criteria:
                    st.markdown(f"- {criterion}")

            st.markdown(f"\n**💡 Explanation:**\n{match.explanation}")


def create_comparison_table(matches):
    """Create a comparison DataFrame for matched properties"""
    data = []
    for match in matches:
        prop = match.property_data
        data.append({
            'Property': str(prop.get('Project Name', 'N/A')),
            'Match Score': f"{match.match_score}%",
            'Location': str(prop.get('Location', 'N/A')),
            'Type': str(prop.get('Project Type', 'N/A')),
            'Price/sqft': str(prop.get('Price per sqft (Enriched)', 'N/A')),
            'Status': str(prop.get('Project Status', 'N/A')),
            'Ideal For': str(prop.get('Ideal For', 'N/A'))
        })
    return pd.DataFrame(data)


def main():
    """Main Streamlit application"""

    # Header
    st.markdown('<p class="main-header">🏠 Bangalore Real Estate Property Matcher - openpools.in</p>', unsafe_allow_html=True)
    st.markdown("---")

    # Load system
    with st.spinner("Loading property database..."):
        loader, matcher, pitch_generator = load_system()

    # Sidebar
    with st.sidebar:
        # Try to load logo.svg, fallback to default if not found
        try:
            st.image("logo.svg", width=150)
        except:
            st.markdown("### openpools.in")

        st.markdown("### About")
        st.info(
            "AI-powered property matching system. "
            "Describe your requirements and get personalized property recommendations."
        )

        st.markdown("### System Stats")
        st.metric("Total Properties", len(loader.get_all_properties()))

        st.markdown("### Navigation")
        page = st.radio(
            "Select Page:",
            ["🏡 Property Matcher", "📊 Browse All Properties", "ℹ️ Help & Examples"]
        )

    # Main content based on selected page
    if page == "🏡 Property Matcher":
        show_property_matcher(loader, matcher, pitch_generator)

    elif page == "📊 Browse All Properties":
        show_all_properties(loader)

    elif page == "ℹ️ Help & Examples":
        show_help_and_examples()


def show_property_matcher(loader, matcher, pitch_generator):
    """Main property matching interface"""

    st.markdown("## Find Your Perfect Property")
    st.markdown("Describe your requirements in natural language or fill out the form below.")

    # Input method selection
    input_method = st.radio(
        "How would you like to provide your requirements?",
        ["✍️ Natural Language (Recommended)", "📋 Structured Form"],
        horizontal=True
    )

    customer_name = st.text_input("Your Name (optional)", placeholder="e.g., Rajesh Kumar")

    if input_method == "✍️ Natural Language (Recommended)":
        customer_input = st.text_area(
            "Describe your property requirements:",
            height=150,
            placeholder="""Example: I'm a software engineer looking for a 3 BHK apartment in North Bangalore near Manyata Tech Park. My budget is around 1.5 to 2 crores. I need modern amenities like gym and swimming pool. Ready to move would be ideal but open to under construction."""
        )

        profile = CustomerProfile(
            raw_input=customer_input,
            name=customer_name if customer_name else None
        )

    else:
        # Structured form
        col1, col2 = st.columns(2)

        with col1:
            budget_min = st.number_input("Minimum Budget (Lakhs)", min_value=0, value=80, step=10)
            budget_max = st.number_input("Maximum Budget (Lakhs)", min_value=0, value=150, step=10)
            property_type = st.selectbox(
                "Property Type",
                ["Any", "2 BHK", "3 BHK", "4 BHK", "Villa", "Plot"]
            )
            purpose = st.selectbox(
                "Purpose",
                ["Self-Use", "Investment", "Rental", "Luxury"]
            )

        with col2:
            regions = st.multiselect(
                "Preferred Regions",
                ["North Bangalore", "South Bangalore", "East Bangalore", "West Bangalore"]
            )
            locations = st.text_input(
                "Preferred Areas (comma-separated)",
                placeholder="e.g., Whitefield, Thanisandra, Yeshwanthpur"
            )
            ready_to_move = st.checkbox("Only Ready to Move")
            amenities = st.text_input(
                "Required Amenities (comma-separated)",
                placeholder="e.g., gym, swimming pool, children's play area"
            )

        # Build text from form
        customer_input = f"""
        Budget: {budget_min} to {budget_max} lakhs.
        Property Type: {property_type}.
        Purpose: {purpose}.
        Regions: {', '.join(regions) if regions else 'Any'}.
        Areas: {locations if locations else 'Any'}.
        {"Only ready to move properties." if ready_to_move else ""}
        {"Required amenities: " + amenities if amenities else ""}
        """

        profile = CustomerProfile(
            raw_input=customer_input,
            name=customer_name if customer_name else None
        )

    # Number of results
    top_n = st.slider("Number of properties to show:", min_value=1, max_value=10, value=5)

    # Search button
    if st.button("🔍 Find Matching Properties", type="primary"):
        if not customer_input or len(customer_input.strip()) < 10:
            st.error("Please provide more detailed requirements.")
            return

        with st.spinner("🤖 AI is analyzing properties and finding best matches..."):
            # Match properties
            matches = matcher.match_properties(profile, top_n=top_n)

        if not matches:
            st.warning("No suitable properties found. Try adjusting your criteria.")
            return

        # Save to session state
        st.session_state['matches'] = matches
        st.session_state['profile'] = profile

        # Display results
        st.success(f"✅ Found {len(matches)} matching properties!")

        # Tabs for different views
        tab1, tab2, tab3, tab4 = st.tabs([
            "🏘️ Matched Properties",
            "💬 Sales Pitch",
            "📊 Comparison",
            "📥 Export"
        ])

        with tab1:
            st.markdown('<p class="sub-header">Your Matched Properties</p>', unsafe_allow_html=True)
            for i, match in enumerate(matches, 1):
                display_property_card(match, i)

        with tab2:
            st.markdown('<p class="sub-header">Personalized Sales Pitch</p>', unsafe_allow_html=True)

            with st.spinner("Generating personalized pitch..."):
                pitch = pitch_generator.generate_pitch(
                    profile,
                    matches[:3],
                    customer_name if customer_name else None
                )

            st.markdown(pitch)

            # Option to generate individual pitches
            if len(matches) > 0:
                st.markdown("---")
                st.markdown("### Individual Property Pitches")
                selected_property = st.selectbox(
                    "Select a property for detailed pitch:",
                    [f"#{i+1}. {m.property_data.get('Project Name')}" for i, m in enumerate(matches)]
                )

                if st.button("Generate Detailed Pitch"):
                    idx = int(selected_property.split('.')[0].replace('#', '')) - 1
                    with st.spinner("Generating detailed pitch..."):
                        individual_pitch = pitch_generator.generate_individual_property_pitch(
                            profile,
                            matches[idx],
                            customer_name if customer_name else None
                        )
                    st.markdown(individual_pitch)

        with tab3:
            st.markdown('<p class="sub-header">Property Comparison</p>', unsafe_allow_html=True)

            # Comparison table
            comparison_df = create_comparison_table(matches)
            st.dataframe(comparison_df, width='stretch')

            # AI-generated comparison
            st.markdown("### AI Analysis")
            with st.spinner("Generating comparative analysis..."):
                comparison = pitch_generator.generate_comparison_pitch(
                    profile,
                    matches[:3],
                    customer_name if customer_name else None
                )
            st.markdown(comparison)

        with tab4:
            st.markdown('<p class="sub-header">Export Results</p>', unsafe_allow_html=True)

            # Prepare export data
            export_data = {
                'timestamp': datetime.now().isoformat(),
                'customer_name': customer_name if customer_name else "Anonymous",
                'requirements': customer_input,
                'matches': [
                    {
                        'rank': i,
                        'match_score': match.match_score,
                        'property': match.property_data,
                        'matching_criteria': match.matching_criteria,
                        'non_matching_criteria': match.non_matching_criteria,
                        'explanation': match.explanation
                    }
                    for i, match in enumerate(matches, 1)
                ]
            }

            # JSON download
            json_str = json.dumps(export_data, indent=2, ensure_ascii=False)
            st.download_button(
                label="📥 Download JSON Report",
                data=json_str,
                file_name=f"property_matches_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json"
            )

            # CSV download
            csv_data = comparison_df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV Comparison",
                data=csv_data,
                file_name=f"property_comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )

            # Text report download
            text_report = f"""
BANGALORE REAL ESTATE - PROPERTY MATCHING REPORT
{'='*70}

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Customer: {customer_name if customer_name else 'Anonymous'}

REQUIREMENTS:
{customer_input}

MATCHED PROPERTIES:
{'='*70}

"""
            for i, match in enumerate(matches, 1):
                prop = match.property_data
                text_report += f"""
{i}. {prop.get('Project Name')} - {match.match_score}% Match
   Location: {prop.get('Location')}, {prop.get('Region')}
   Type: {prop.get('Project Type')}
   Price: {prop.get('Price per sqft (Enriched)')}
   Status: {prop.get('Project Status')}
   Explanation: {match.explanation}

"""

            st.download_button(
                label="📥 Download Text Report",
                data=text_report,
                file_name=f"property_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )


def show_all_properties(loader):
    """Browse all available properties"""
    st.markdown("## Browse All Properties")

    all_properties = loader.get_all_properties()

    # Filters
    col1, col2, col3 = st.columns(3)

    with col1:
        region_filter = st.multiselect(
            "Filter by Region",
            loader.get_unique_regions()
        )

    with col2:
        location_filter = st.multiselect(
            "Filter by Location",
            loader.get_unique_locations()
        )

    with col3:
        status_filter = st.multiselect(
            "Filter by Status",
            ["Ready to Move", "Under Construction"]
        )

    # Apply filters
    filtered_properties = all_properties

    if region_filter:
        filtered_properties = [
            p for p in filtered_properties
            if any(region in str(p.get('Region', '')) for region in region_filter)
        ]

    if location_filter:
        filtered_properties = [
            p for p in filtered_properties
            if any(loc in str(p.get('Location', '')) for loc in location_filter)
        ]

    if status_filter:
        filtered_properties = [
            p for p in filtered_properties
            if any(status.lower() in str(p.get('Project Status', '')).lower() for status in status_filter)
        ]

    st.markdown(f"### Showing {len(filtered_properties)} of {len(all_properties)} properties")

    # Create DataFrame
    df_data = []
    for prop in filtered_properties:
        df_data.append({
            'Project Name': str(prop.get('Project Name', 'N/A')),
            'Developer': str(prop.get('Developer', 'N/A')),
            'Location': str(prop.get('Location', 'N/A')),
            'Region': str(prop.get('Region', 'N/A')),
            'Type': str(prop.get('Project Type', 'N/A')),
            'Price/sqft': str(prop.get('Price per sqft (Enriched)', 'N/A')),
            'Status': str(prop.get('Project Status', 'N/A')),
            'Ideal For': str(prop.get('Ideal For', 'N/A'))
        })

    df = pd.DataFrame(df_data)

    # Display as interactive table
    st.dataframe(df, width='stretch', height=600)

    # Property details on selection
    if len(filtered_properties) > 0:
        st.markdown("---")
        st.markdown("### Property Details")
        selected_idx = st.selectbox(
            "Select a property to view details:",
            range(len(filtered_properties)),
            format_func=lambda i: filtered_properties[i].get('Project Name', 'N/A')
        )

        prop = filtered_properties[selected_idx]

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"**Developer:** {prop.get('Developer', 'N/A')}")
            st.markdown(f"**Location:** {prop.get('Location', 'N/A')}")
            st.markdown(f"**Region:** {prop.get('Region', 'N/A')}")
            st.markdown(f"**Type:** {prop.get('Project Type', 'N/A')}")
            st.markdown(f"**Price:** {prop.get('Price per sqft (Enriched)', 'N/A')}")
            st.markdown(f"**Status:** {prop.get('Project Status', 'N/A')}")

        with col2:
            st.markdown(f"**Amenities:** {prop.get('Key Amenities', 'N/A')}")
            st.markdown(f"**Nearby:** {prop.get('Nearby Developments', 'N/A')}")
            st.markdown(f"**Ideal For:** {prop.get('Ideal For', 'N/A')}")
            st.markdown(f"**Payment:** {prop.get('Payment Feasibility Plans', 'N/A')}")
            st.markdown(f"**RERA:** {prop.get('RERA Status (Enriched)', 'N/A')}")


def show_help_and_examples():
    """Help and examples page"""
    st.markdown("## Help & Usage Examples")

    tab1, tab2, tab3 = st.tabs(["📖 How to Use", "💡 Examples", "❓ FAQ"])

    with tab1:
        st.markdown("""
        ### How to Use This Application

        #### Step 1: Describe Your Requirements
        You can either:
        - **Natural Language**: Simply describe what you're looking for (recommended)
        - **Structured Form**: Fill out specific fields

        #### Step 2: Get Matches
        Click "Find Matching Properties" and the AI will:
        - Parse your requirements
        - Match against 82 properties
        - Score each property (0-100%)
        - Return top matches

        #### Step 3: Review Results
        - **Matched Properties**: See detailed property information
        - **Sales Pitch**: Get personalized recommendations
        - **Comparison**: Compare properties side-by-side
        - **Export**: Download reports in JSON, CSV, or TXT

        #### Tips for Best Results
        - Be specific about budget, location, and property type
        - Mention your purpose (self-use, investment, rental)
        - Include any must-have amenities
        - State if you prefer ready to move vs under construction
        """)

    with tab2:
        st.markdown("""
        ### Example Inputs

        #### Example 1: Software Engineer - Self Use
        ```
        I'm a software engineer working in Manyata Tech Park. Looking for a 3 BHK
        apartment in North Bangalore within 15-20 minutes of my office. Budget is
        around 1.5 to 2 crores. Need modern amenities like gym, swimming pool, and
        children's play area for my family. Ready to move would be ideal but open
        to under construction if possession is within 2 years.
        ```

        #### Example 2: Investment Property
        ```
        Looking to invest in Bangalore real estate for rental income. Budget 80 lakhs
        to 1.2 crores. Prefer areas with high rental demand near IT parks or tech hubs.
        2 or 3 BHK both fine. Good appreciation potential over next 5 years is important.
        ```

        #### Example 3: Retired Couple
        ```
        We are a retired couple looking for a peaceful 2 BHK in South Bangalore.
        Budget under 1.5 crores. Need ready to move property near good hospitals.
        Prefer ground or first floor. Don't need fancy amenities but security and
        maintenance are important.
        ```

        #### Example 4: Plot Investment
        ```
        Want to buy a residential plot in North Bangalore for future construction.
        Looking at Devanahalli or areas near the airport. Budget 60-80 lakhs.
        Must be RERA approved with clear title. Prefer gated plotted developments.
        ```
        """)

    with tab3:
        st.markdown("""
        ### Frequently Asked Questions

        **Q: How does the AI matching work?**
        A: The system uses Google Gemini AI to understand your requirements in natural language,
        then scores each property based on location, budget, type, amenities, and your specific needs.

        **Q: What does the match score mean?**
        A:
        - 85-100%: Excellent match, highly recommended
        - 70-84%: Very good match
        - 55-69%: Good match with minor compromises
        - 40-54%: Fair match
        - 20-39%: Weak match

        **Q: Why do some requirements not match?**
        A: Perfect matches are rare. The system is transparent about what doesn't match
        so you can make informed decisions about trade-offs.

        **Q: Can I save my results?**
        A: Yes! Use the "Export" tab to download your results in JSON, CSV, or TXT format.

        **Q: How accurate is the budget matching?**
        A: The system uses price per sqft data. Actual property prices depend on the
        specific unit size and floor. Always verify final pricing with the developer.

        **Q: Can I search for plots or villas?**
        A: Yes! The database includes apartments, villas, and plots. Just mention
        your preferred type in your requirements.
        """)


if __name__ == "__main__":
    main()
