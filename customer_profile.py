"""
Customer Profile Module
Handles customer requirement collection and profile creation
"""

from typing import Dict, Any, Optional, List
from dataclasses import dataclass, asdict
import json


@dataclass
class CustomerProfile:
    """Data class to store customer profile information"""

    # Basic Information
    name: Optional[str] = None
    profession: Optional[str] = None

    # Budget & Financial
    budget_min: Optional[float] = None
    budget_max: Optional[float] = None
    property_size_sqft_min: Optional[float] = None
    property_size_sqft_max: Optional[float] = None

    # Property Type Preferences
    property_type: Optional[str] = None  # "2 BHK", "3 BHK", "Villa", "Plot", etc.

    # Purpose
    purpose: Optional[str] = None  # "self-use", "investment", "rental", etc.
    expected_returns: Optional[str] = None  # For investment properties

    # Location Preferences
    preferred_areas: Optional[List[str]] = None
    preferred_regions: Optional[List[str]] = None  # North, South, East, West

    # Property Preferences
    floor_preference: Optional[str] = None
    direction_preference: Optional[str] = None  # North, South, East, West facing
    vastu_important: Optional[bool] = None

    # Status Preference
    ready_to_move: Optional[bool] = None
    under_construction_ok: Optional[bool] = True

    # Amenities Requirements
    required_amenities: Optional[List[str]] = None

    # Other Requirements
    nearby_preferences: Optional[List[str]] = None  # Schools, hospitals, metro, tech parks
    payment_flexibility: Optional[str] = None

    # Free-form text from customer
    additional_notes: Optional[str] = None
    raw_input: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert profile to dictionary"""
        return asdict(self)

    def to_json(self) -> str:
        """Convert profile to JSON string"""
        return json.dumps(self.to_dict(), indent=2, ensure_ascii=False)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'CustomerProfile':
        """Create profile from dictionary"""
        return cls(**data)

    def get_summary(self) -> str:
        """Get human-readable summary of customer profile"""
        summary_parts = []

        if self.name:
            summary_parts.append(f"Customer: {self.name}")
        if self.profession:
            summary_parts.append(f"Profession: {self.profession}")

        if self.budget_min or self.budget_max:
            budget_str = "Budget: "
            if self.budget_min:
                budget_str += f"₹{self.budget_min/10000000:.1f}M"
            if self.budget_max:
                budget_str += f" - ₹{self.budget_max/10000000:.1f}M"
            summary_parts.append(budget_str)

        if self.property_type:
            summary_parts.append(f"Property Type: {self.property_type}")

        if self.purpose:
            summary_parts.append(f"Purpose: {self.purpose}")

        if self.preferred_areas:
            summary_parts.append(f"Preferred Areas: {', '.join(self.preferred_areas)}")

        if self.preferred_regions:
            summary_parts.append(f"Preferred Regions: {', '.join(self.preferred_regions)}")

        if self.required_amenities:
            summary_parts.append(f"Must-have Amenities: {', '.join(self.required_amenities)}")

        if self.ready_to_move:
            summary_parts.append("Status: Ready to Move only")
        elif self.under_construction_ok:
            summary_parts.append("Status: Open to Under Construction")

        if self.vastu_important:
            summary_parts.append("Vastu: Important")

        if self.additional_notes:
            summary_parts.append(f"Notes: {self.additional_notes}")

        return "\n".join(summary_parts)


class CustomerProfileCollector:
    """Collects and processes customer requirements"""

    def __init__(self):
        self.profile = CustomerProfile()

    def collect_from_text(self, text: str) -> CustomerProfile:
        """
        Create a basic profile from free-form text input
        Note: This creates a basic profile. The AI matching engine will parse the text more deeply.
        """
        self.profile.raw_input = text
        self.profile.additional_notes = text
        return self.profile

    def collect_interactive(self) -> CustomerProfile:
        """Collect customer profile through interactive prompts"""
        print("=== Real Estate Property Matching - Customer Profile ===\n")

        # Basic info
        self.profile.name = input("Name (optional): ").strip() or None
        self.profile.profession = input("Profession (optional): ").strip() or None

        # Budget
        print("\n--- Budget ---")
        try:
            budget_min = input("Minimum budget in Lakhs (e.g., 90 for ₹90L): ").strip()
            if budget_min:
                self.profile.budget_min = float(budget_min) * 100000
        except:
            pass

        try:
            budget_max = input("Maximum budget in Lakhs (e.g., 150 for ₹1.5Cr): ").strip()
            if budget_max:
                self.profile.budget_max = float(budget_max) * 100000
        except:
            pass

        # Property type
        print("\n--- Property Preferences ---")
        self.profile.property_type = input("Property type (e.g., 2 BHK, 3 BHK, Villa, Plot): ").strip() or None

        # Purpose
        purpose_input = input("Purpose (self-use/investment/rental): ").strip()
        if purpose_input:
            self.profile.purpose = purpose_input.lower()

        # Location
        print("\n--- Location Preferences ---")
        areas = input("Preferred areas (comma-separated, e.g., Whitefield, Yeshwanthpur): ").strip()
        if areas:
            self.profile.preferred_areas = [a.strip() for a in areas.split(',')]

        regions = input("Preferred regions (comma-separated, e.g., North, East): ").strip()
        if regions:
            self.profile.preferred_regions = [r.strip() for r in regions.split(',')]

        # Status
        print("\n--- Property Status ---")
        ready = input("Only ready to move properties? (yes/no): ").strip().lower()
        if ready == 'yes':
            self.profile.ready_to_move = True
            self.profile.under_construction_ok = False

        # Additional notes
        print("\n--- Additional Requirements ---")
        notes = input("Any other specific requirements: ").strip()
        if notes:
            self.profile.additional_notes = notes

        return self.profile

    def save_profile(self, filename: str):
        """Save profile to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(self.profile.to_json())
        print(f"Profile saved to {filename}")

    @staticmethod
    def load_profile(filename: str) -> CustomerProfile:
        """Load profile from JSON file"""
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return CustomerProfile.from_dict(data)


if __name__ == "__main__":
    # Example usage
    collector = CustomerProfileCollector()

    # Example 1: From text
    text = """I'm a software engineer looking for a 3 BHK apartment in North Bangalore,
    preferably near Manyata Tech Park. My budget is around ₹1.5 Crores.
    I need it for self-use and prefer ready to move properties."""

    profile = collector.collect_from_text(text)
    print("\n=== Customer Profile ===")
    print(profile.get_summary())

    # Example 2: Interactive (commented out)
    # profile = collector.collect_interactive()
    # print("\n=== Your Profile ===")
    # print(profile.get_summary())
