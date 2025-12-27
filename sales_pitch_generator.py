"""
AI-Powered Sales Pitch Generator
Generates personalized sales pitches for matched properties using Gemini
"""

from typing import List
from customer_profile import CustomerProfile
from property_matcher import PropertyMatch
import gemini


class SalesPitchGenerator:
    """Generates personalized sales pitches using Gemini AI"""

    def generate_pitch(
        self,
        customer_profile: CustomerProfile,
        matched_properties: List[PropertyMatch],
        customer_name: str = None
    ) -> str:
        """
        Generate a personalized sales pitch for the customer
        based on their profile and matched properties
        """
        # Prepare customer context
        customer_context = self._prepare_customer_context(customer_profile, customer_name)

        # Prepare properties context
        properties_context = self._prepare_properties_context(matched_properties)

        try:
            return gemini.generate_sales_pitch(customer_context, properties_context)
        except Exception as e:
            return f"Error generating sales pitch: {str(e)}"

    def generate_individual_property_pitch(
        self,
        customer_profile: CustomerProfile,
        property_match: PropertyMatch,
        customer_name: str = None
    ) -> str:
        """
        Generate a focused pitch for a single property
        Useful for follow-up communications
        """
        customer_context = self._prepare_customer_context(customer_profile, customer_name)

        match_analysis = {
            'match_score': property_match.match_score,
            'matching_criteria': property_match.matching_criteria,
            'non_matching_criteria': property_match.non_matching_criteria,
            'explanation': property_match.explanation
        }

        try:
            return gemini.generate_individual_property_pitch(
                customer_context,
                property_match.property_data,
                match_analysis
            )
        except Exception as e:
            return f"Error generating property pitch: {str(e)}"

    def generate_comparison_pitch(
        self,
        customer_profile: CustomerProfile,
        properties: List[PropertyMatch],
        customer_name: str = None
    ) -> str:
        """
        Generate a comparative analysis of multiple properties
        Helps customers make informed decisions
        """
        customer_context = self._prepare_customer_context(customer_profile, customer_name)
        properties_context = self._prepare_properties_context(properties)

        try:
            return gemini.generate_comparison_pitch(customer_context, properties_context)
        except Exception as e:
            return f"Error generating comparison: {str(e)}"

    def _prepare_customer_context(self, profile: CustomerProfile, customer_name: str = None) -> str:
        """Prepare customer context for the AI prompt"""
        context_parts = ["CUSTOMER PROFILE:"]

        if customer_name:
            context_parts.append(f"Name: {customer_name}")
        elif profile.name:
            context_parts.append(f"Name: {profile.name}")

        if profile.profession:
            context_parts.append(f"Profession: {profile.profession}")

        if profile.raw_input:
            context_parts.append(f"\nCustomer's Requirements (in their words):\n{profile.raw_input}")

        if profile.get_summary():
            context_parts.append(f"\nStructured Profile:\n{profile.get_summary()}")

        return "\n".join(context_parts)

    def _prepare_properties_context(self, matched_properties: List[PropertyMatch]) -> str:
        """Prepare matched properties context for the AI prompt"""
        context_parts = ["MATCHED PROPERTIES:\n"]

        for i, match in enumerate(matched_properties, 1):
            prop = match.property_data
            context_parts.append(f"\n--- Property {i} (Match Score: {match.match_score}%) ---")
            context_parts.append(f"Name: {prop.get('Project Name')}")
            context_parts.append(f"Developer: {prop.get('Developer')}")
            context_parts.append(f"Location: {prop.get('Location')}, {prop.get('Region')}")
            context_parts.append(f"Type: {prop.get('Project Type')}")
            context_parts.append(f"Price: {prop.get('Price per sqft (Enriched)')}")
            context_parts.append(f"Status: {prop.get('Project Status')}")
            context_parts.append(f"Amenities: {prop.get('Key Amenities')}")
            context_parts.append(f"Nearby: {prop.get('Nearby Developments')}")
            context_parts.append(f"Ideal For: {prop.get('Ideal For')}")
            context_parts.append(f"Payment Plans: {prop.get('Payment Feasibility Plans')}")
            context_parts.append(f"\nMatch Analysis:")
            context_parts.append(f"  - Matches: {', '.join(match.matching_criteria)}")
            context_parts.append(f"  - Doesn't Match: {', '.join(match.non_matching_criteria)}")
            context_parts.append(f"  - Explanation: {match.explanation}")

        return "\n".join(context_parts)


if __name__ == "__main__":
    # Test the sales pitch generator
    from property_loader import PropertyLoader
    from property_matcher import PropertyMatcher

    # Load properties and create matcher
    loader = PropertyLoader()
    matcher = PropertyMatcher(loader)

    # Test customer
    customer_input = """
    I'm a software engineer looking for a 3 BHK apartment in North Bangalore.
    My budget is around 1.5 to 2 Crores. I prefer areas near Manyata Tech Park.
    I need it for self-use with my family.
    """

    profile = CustomerProfile(
        raw_input=customer_input,
        name="Rajesh Kumar",
        profession="Software Engineer"
    )

    # Get matches
    print("Finding matching properties...")
    matches = matcher.match_properties(profile, top_n=3)

    # Generate pitch
    print("\n" + "="*60)
    print("GENERATING SALES PITCH")
    print("="*60 + "\n")

    pitch_generator = SalesPitchGenerator()
    pitch = pitch_generator.generate_pitch(profile, matches, "Rajesh")

    print(pitch)

    # Also generate a comparison
    print("\n\n" + "="*60)
    print("GENERATING COMPARISON")
    print("="*60 + "\n")

    comparison = pitch_generator.generate_comparison_pitch(profile, matches, "Rajesh")
    print(comparison)
