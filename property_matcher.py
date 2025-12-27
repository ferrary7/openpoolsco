"""
AI-Powered Property Matching Engine
Uses Google Gemini to understand customer requirements and match properties
"""

from typing import List, Dict, Any
from dataclasses import dataclass
from customer_profile import CustomerProfile
from property_loader import PropertyLoader
import gemini


@dataclass
class PropertyMatch:
    """Represents a matched property with score and explanation"""
    property_data: Dict[str, Any]
    match_score: float  # 0-100
    matching_criteria: List[str]
    non_matching_criteria: List[str]
    explanation: str


class PropertyMatcher:
    """AI-powered property matching engine using Gemini"""

    def __init__(self, property_loader: PropertyLoader):
        """Initialize matcher with property data"""
        self.property_loader = property_loader
        self.all_properties = property_loader.get_all_properties()

    def parse_customer_requirements(self, customer_input: str) -> Dict[str, Any]:
        """
        Use Gemini to parse free-form customer input into structured requirements
        """
        try:
            return gemini.parse_customer_requirements(customer_input)
        except Exception as e:
            print(f"Error parsing customer requirements: {e}")
            return {}

    def match_properties(self, customer_profile: CustomerProfile, top_n: int = 5) -> List[PropertyMatch]:
        """
        Match properties to customer requirements using AI
        Returns top N matched properties with scores and explanations
        """
        # Parse the raw input if available
        parsed_reqs = {}
        if customer_profile.raw_input:
            parsed_reqs = self.parse_customer_requirements(customer_profile.raw_input)

        # Prepare customer requirements summary
        customer_summary = self._prepare_customer_summary(customer_profile, parsed_reqs)

        # Get initial candidate properties (pre-filter for efficiency)
        candidates = self._pre_filter_properties(customer_profile, parsed_reqs)

        print(f"Pre-filtered to {len(candidates)} candidate properties")

        # Score and rank each candidate using AI
        matches = []
        for prop in candidates:
            match = self._score_property(prop, customer_summary)
            if match.match_score > 20:  # Only include properties with >20% match
                matches.append(match)

        # Sort by match score
        matches.sort(key=lambda x: x.match_score, reverse=True)

        return matches[:top_n]

    def _prepare_customer_summary(self, profile: CustomerProfile, parsed_reqs: Dict) -> str:
        """Prepare a comprehensive customer summary for AI matching"""
        import json

        summary_parts = []

        if profile.raw_input:
            summary_parts.append(f"Raw Requirements: {profile.raw_input}")

        if parsed_reqs:
            summary_parts.append(f"\nParsed Requirements: {json.dumps(parsed_reqs, indent=2)}")

        if profile.get_summary():
            summary_parts.append(f"\nStructured Profile: {profile.get_summary()}")

        return "\n".join(summary_parts)

    def _pre_filter_properties(self, profile: CustomerProfile, parsed_reqs: Dict) -> List[Dict]:
        """Pre-filter properties based on hard constraints to reduce AI processing"""
        candidates = self.all_properties.copy()

        # Filter by region if specified
        if parsed_reqs.get('preferred_regions'):
            filtered = []
            for prop in candidates:
                prop_region = str(prop.get('Region', '')).lower()
                for pref_region in parsed_reqs['preferred_regions']:
                    if pref_region.lower() in prop_region:
                        filtered.append(prop)
                        break
            if filtered:
                candidates = filtered

        # Filter by location if specified
        if parsed_reqs.get('preferred_locations'):
            filtered = []
            for prop in candidates:
                prop_location = str(prop.get('Location', '')).lower()
                for pref_loc in parsed_reqs['preferred_locations']:
                    if pref_loc.lower() in prop_location:
                        filtered.append(prop)
                        break
            if filtered:
                candidates = filtered

        # Filter by ready to move if required
        if parsed_reqs.get('ready_to_move_only'):
            candidates = [p for p in candidates
                         if 'ready to move' in str(p.get('Project Status', '')).lower()]

        return candidates

    def _score_property(self, property_data: Dict, customer_summary: str) -> PropertyMatch:
        """Score a single property against customer requirements using AI"""
        try:
            result = gemini.score_property(property_data, customer_summary)

            return PropertyMatch(
                property_data=property_data,
                match_score=result.get('match_score', 0),
                matching_criteria=result.get('matching_criteria', []),
                non_matching_criteria=result.get('non_matching_criteria', []),
                explanation=result.get('explanation', '')
            )

        except Exception as e:
            print(f"Error scoring property {property_data.get('Project Name')}: {e}")
            # Return a default low-score match
            return PropertyMatch(
                property_data=property_data,
                match_score=0,
                matching_criteria=[],
                non_matching_criteria=[],
                explanation=f"Error analyzing this property: {str(e)}"
            )


if __name__ == "__main__":
    # Test the matcher
    from property_loader import PropertyLoader

    loader = PropertyLoader()
    matcher = PropertyMatcher(loader)

    # Test customer input
    customer_input = """
    I'm a software engineer looking for a 3 BHK apartment in North Bangalore.
    My budget is around 1.5 to 2 Crores. I prefer areas near Manyata Tech Park
    or Hebbal. I need it for self-use with my family. Ready to move would be ideal
    but I'm open to under construction if it's a good deal. Looking for modern amenities
    like gym, swimming pool, and children's play area.
    """

    print("Parsing customer requirements...")
    parsed = matcher.parse_customer_requirements(customer_input)
    import json
    print(json.dumps(parsed, indent=2))

    print("\nFinding matching properties...")
    profile = CustomerProfile(raw_input=customer_input)
    matches = matcher.match_properties(profile, top_n=3)

    print(f"\nFound {len(matches)} matches:")
    for i, match in enumerate(matches, 1):
        print(f"\n=== Match #{i} - Score: {match.match_score}% ===")
        print(f"Property: {match.property_data.get('Project Name')}")
        print(f"Location: {match.property_data.get('Location')}")
        print(f"Explanation: {match.explanation}")
