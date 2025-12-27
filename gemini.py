"""
Centralized Gemini API Module
All Gemini API interactions go through this module
"""

import os
from typing import Dict, Any, Optional
from google import genai
from dotenv import load_dotenv


class GeminiClient:
    """Singleton client for Gemini API interactions"""

    _instance = None
    _client = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(GeminiClient, cls).__new__(cls)
            cls._initialize_client()
        return cls._instance

    @classmethod
    def _initialize_client(cls):
        """Initialize the Gemini client with API key"""
        load_dotenv()
        api_key = os.getenv('GOOGLE_API_KEY')
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env file")
        cls._client = genai.Client(api_key=api_key)

    @classmethod
    def get_client(cls):
        """Get the Gemini client instance"""
        if cls._client is None:
            cls._initialize_client()
        return cls._client


def generate_content(prompt: str, model: str = 'gemini-2.5-flash') -> str:
    """
    Generate content using Gemini API

    Args:
        prompt: The prompt to send to Gemini
        model: The model to use (default: gemini-2.5-flash)

    Returns:
        Generated text response
    """
    client = GeminiClient.get_client()
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )
    return response.text.strip()


def parse_json_response(prompt: str, model: str = 'gemini-2.5-flash') -> Dict[str, Any]:
    """
    Generate content and parse JSON response from Gemini
    Handles markdown code blocks and returns parsed JSON

    Args:
        prompt: The prompt to send to Gemini (should request JSON output)
        model: The model to use (default: gemini-2.5-flash)

    Returns:
        Parsed JSON as dictionary

    Raises:
        ValueError: If response is not valid JSON
    """
    import json

    response_text = generate_content(prompt, model)

    # Clean markdown code blocks
    if response_text.startswith('```json'):
        response_text = response_text[7:]
    if response_text.startswith('```'):
        response_text = response_text[3:]
    if response_text.endswith('```'):
        response_text = response_text[:-3]

    response_text = response_text.strip()

    try:
        return json.loads(response_text)
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse JSON response: {e}\nResponse: {response_text}")


# ===== CUSTOMER REQUIREMENTS PARSING =====

def parse_customer_requirements(customer_input: str) -> Dict[str, Any]:
    """
    Parse customer requirements from natural language into structured format

    Args:
        customer_input: Free-form customer requirements text

    Returns:
        Dictionary with parsed requirements
    """
    prompt = f"""
You are a real estate assistant helping to understand customer requirements for property search in Bangalore.

Analyze the following customer input and extract structured information:

Customer Input: "{customer_input}"

Extract and return a JSON object with the following fields (use null for missing information):
{{
    "budget_min_lakhs": <number or null>,
    "budget_max_lakhs": <number or null>,
    "property_types": [<list of strings: "2 BHK", "3 BHK", "Villa", "Plot", etc.>],
    "purpose": "<self-use/investment/rental/luxury>",
    "preferred_locations": [<list of specific area names in Bangalore>],
    "preferred_regions": [<list of regions: "North Bangalore", "South Bangalore", "East Bangalore", "West Bangalore">],
    "ready_to_move_only": <true/false>,
    "under_construction_ok": <true/false>,
    "required_amenities": [<list of specific amenities mentioned>],
    "nearby_preferences": [<schools, hospitals, tech parks, metro, etc.>],
    "vastu_important": <true/false>,
    "expected_returns": "<for investment properties>",
    "floor_preference": "<ground, middle, top, penthouse, etc.>",
    "direction_preference": "<north, south, east, west facing>",
    "profession": "<if mentioned>",
    "family_size": "<if mentioned>",
    "key_priorities": [<list of top 3-5 priorities extracted from the input>]
}}

Return ONLY the JSON object, nothing else.
"""

    return parse_json_response(prompt)


# ===== PROPERTY SCORING =====

def score_property(property_data: Dict[str, Any], customer_summary: str) -> Dict[str, Any]:
    """
    Score a property against customer requirements

    Args:
        property_data: Dictionary containing property information
        customer_summary: Text summary of customer requirements

    Returns:
        Dictionary with match_score, matching_criteria, non_matching_criteria, explanation
    """
    import json

    property_json = json.dumps(property_data, indent=2, ensure_ascii=False)

    prompt = f"""
You are a real estate matching expert. Score how well this property matches the customer's requirements.

CUSTOMER REQUIREMENTS:
{customer_summary}

PROPERTY DETAILS:
{property_json}

Analyze the match and provide:
1. Match Score (0-100): How well does this property match the customer's needs?
2. Matching Criteria: List of requirements that ARE met
3. Non-Matching Criteria: List of requirements that are NOT met
4. Brief Explanation: Why this property is or isn't a good match

SCORING GUIDELINES:
- 90-100: Excellent match - meets ALL or nearly all key requirements
- 75-89: Very good match - meets most key requirements with minor gaps
- 60-74: Good match - meets several requirements but has some notable gaps
- 45-59: Fair match - meets basic requirements but missing several preferences
- 30-44: Weak match - only partially matches requirements
- 0-29: Poor match - very few requirements met

SCORING CRITERIA (in order of importance):
1. Location Match (25 points): Region, area, proximity to work/amenities
2. Budget Fit (25 points): Price per sqft fits customer budget (calculate rough total)
3. Property Type (20 points): BHK configuration, villa, plot as requested
4. Purpose Alignment (15 points): Self-use, investment, rental as needed
5. Status (10 points): Ready to move vs under construction preference
6. Amenities (5 points): Requested amenities present

Be specific and accurate. Use the full 0-100 scale. Properties that match well should score 80+.

Return a JSON object:
{{
    "match_score": <number 0-100>,
    "matching_criteria": [<list of strings>],
    "non_matching_criteria": [<list of strings>],
    "explanation": "<2-3 sentence explanation>"
}}

Return ONLY the JSON object.
"""

    return parse_json_response(prompt)


# ===== SALES PITCH GENERATION =====

def generate_sales_pitch(customer_context: str, properties_context: str) -> str:
    """
    Generate personalized sales pitch for matched properties

    Args:
        customer_context: Text describing customer profile and requirements
        properties_context: Text describing matched properties

    Returns:
        Generated sales pitch text
    """
    prompt = f"""
You are an expert real estate sales consultant in Bangalore with deep market knowledge and excellent communication skills.

Generate a personalized, compelling sales message for this customer based on their requirements and the matched properties.

{customer_context}

{properties_context}

Create a sales pitch that:

1. **Opening**: Warmly acknowledge the customer and show you understand their specific needs
2. **Property Recommendations**: Present the matched properties in order of best fit
   - For each property, highlight specific features that match their requirements
   - Reference actual details from the property data (amenities, location, nearby developments)
   - Explain why each property is suitable for their purpose (self-use/investment/rental)
   - Be transparent about any limitations or trade-offs
3. **Value Proposition**: Explain the unique benefits and opportunities
4. **Call to Action**: Encourage next steps (site visit, more information, etc.)

Style Guidelines:
- Professional yet warm and conversational
- Use specific details, not generic descriptions
- Be honest about imperfect matches - transparency builds trust
- Keep it concise but informative (300-500 words)
- Focus on the customer's stated priorities
- Use Indian real estate terminology and context

Generate the sales pitch now:
"""

    return generate_content(prompt)


def generate_individual_property_pitch(customer_context: str, property_data: Dict[str, Any],
                                      match_analysis: Dict[str, Any]) -> str:
    """
    Generate detailed pitch for a single property

    Args:
        customer_context: Text describing customer profile
        property_data: Dictionary with property details
        match_analysis: Dictionary with match score, criteria, explanation

    Returns:
        Generated property pitch text
    """
    import json

    property_json = json.dumps(property_data, indent=2, ensure_ascii=False)

    prompt = f"""
You are a real estate sales consultant. Create a detailed, personalized pitch for this specific property.

{customer_context}

PROPERTY DETAILS:
{property_json}

MATCH ANALYSIS:
- Match Score: {match_analysis.get('match_score', 0)}%
- What Matches: {', '.join(match_analysis.get('matching_criteria', []))}
- What Doesn't Match: {', '.join(match_analysis.get('non_matching_criteria', []))}
- Explanation: {match_analysis.get('explanation', '')}

Create a detailed property pitch (200-300 words) that:
1. Introduces the property with its key highlights
2. Explains why it's suitable for this customer specifically
3. Highlights the most relevant amenities and nearby developments
4. Addresses any concerns or mismatches honestly
5. Explains the investment/lifestyle value
6. Includes a call to action

Be specific, reference actual details, and maintain a professional yet warm tone.
"""

    return generate_content(prompt)


def generate_comparison_pitch(customer_context: str, properties_context: str) -> str:
    """
    Generate comparative analysis of multiple properties

    Args:
        customer_context: Text describing customer profile
        properties_context: Text describing properties to compare

    Returns:
        Generated comparison text
    """
    prompt = f"""
You are a real estate consultant helping a customer compare properties.

{customer_context}

{properties_context}

Create a comparative analysis that helps the customer understand the trade-offs:

1. **Quick Overview**: Brief summary of each property
2. **Side-by-Side Comparison**: Compare on key factors:
   - Location & Connectivity
   - Budget & Value
   - Amenities & Lifestyle
   - Investment Potential / Self-use Suitability
   - Timeline (Ready vs Under Construction)
3. **Recommendation**: Based on their priorities, which property (or properties) would you recommend and why?

Be objective, use specific details, and help them make an informed decision.
Keep it structured and easy to scan (use bullet points, headings).
"""

    return generate_content(prompt)
