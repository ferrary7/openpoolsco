"""
Bangalore Real Estate Property Matching System
Main Application - Combines all components
"""

import os
import sys
from datetime import datetime
from typing import List, Dict, Any
import json

from property_loader import PropertyLoader
from customer_profile import CustomerProfile, CustomerProfileCollector
from property_matcher import PropertyMatcher, PropertyMatch
from sales_pitch_generator import SalesPitchGenerator


class RealEstateMatchingApp:
    """Main application for property matching and sales pitch generation"""

    def __init__(self):
        """Initialize the application with all components"""
        print("Initializing Bangalore Real Estate Matching System...")
        self.property_loader = PropertyLoader()
        self.matcher = PropertyMatcher(self.property_loader)
        self.pitch_generator = SalesPitchGenerator()
        print("System ready!\n")

    def run_interactive(self):
        """Run interactive mode for collecting customer requirements"""
        print("="*70)
        print(" BANGALORE REAL ESTATE - AI PROPERTY MATCHING SYSTEM")
        print("="*70)
        print()

        # Collect customer profile
        collector = CustomerProfileCollector()

        print("Let's understand your requirements. You can either:")
        print("1. Describe your requirements in your own words (recommended)")
        print("2. Fill out a structured questionnaire")
        print()

        choice = input("Choose option (1 or 2): ").strip()

        if choice == "2":
            profile = collector.collect_interactive()
        else:
            print("\nPlease describe your property requirements in detail:")
            print("(Include: budget, location preferences, property type, purpose, etc.)")
            print()
            user_input = input("Your requirements: ").strip()

            if not user_input:
                print("No input provided. Exiting.")
                return

            # Get name for personalization
            name = input("\nYour name (optional, for personalization): ").strip() or None

            profile = CustomerProfile(raw_input=user_input, name=name)

        # Process and match
        self.process_customer(profile)

    def process_customer(self, profile: CustomerProfile, top_n: int = 5):
        """Process a customer profile and generate matches + pitch"""

        print("\n" + "="*70)
        print(" PROCESSING YOUR REQUIREMENTS")
        print("="*70)

        # Match properties
        print("\nAnalyzing properties and finding best matches...")
        matches = self.matcher.match_properties(profile, top_n=top_n)

        if not matches:
            print("\nNo suitable properties found matching your requirements.")
            print("Please try adjusting your criteria or contact us for personalized assistance.")
            return

        print(f"\nFound {len(matches)} matching properties!")

        # Generate and save report
        report = self.generate_report(profile, matches)
        self.save_report(report, profile.name or "customer")

        # Display results
        print("\n" + "="*70)
        print(" YOUR MATCHED PROPERTIES")
        print("="*70)
        self.display_matches(matches)

        print("\n" + "="*70)
        print(" PERSONALIZED RECOMMENDATION")
        print("="*70)
        print("\nGenerating personalized sales pitch...")
        pitch = self.pitch_generator.generate_pitch(profile, matches[:3], profile.name)
        print("\n" + pitch)

        print("\n" + "="*70)
        print(" DETAILED COMPARISON")
        print("="*70)
        print("\nGenerating property comparison...")
        comparison = self.pitch_generator.generate_comparison_pitch(profile, matches[:3], profile.name)
        print("\n" + comparison)

        print("\n" + "="*70)
        print(f" Report saved! Check 'output/' folder for detailed report.")
        print("="*70)

    def process_from_text(self, customer_text: str, customer_name: str = None, top_n: int = 5):
        """Process customer requirements from text input"""
        profile = CustomerProfile(raw_input=customer_text, name=customer_name)
        self.process_customer(profile, top_n)

    def display_matches(self, matches: List[PropertyMatch]):
        """Display matched properties in a readable format"""
        for i, match in enumerate(matches, 1):
            prop = match.property_data
            print(f"\n{'='*70}")
            print(f" PROPERTY {i} - Match Score: {match.match_score}%")
            print(f"{'='*70}")
            print(f"Name: {prop.get('Project Name')}")
            print(f"Developer: {prop.get('Developer')}")
            print(f"Location: {prop.get('Location')}, {prop.get('Region')}")
            print(f"Type: {prop.get('Project Type')}")
            print(f"Price: {prop.get('Price per sqft (Enriched)')}")
            print(f"Status: {prop.get('Project Status')}")
            print(f"Amenities: {prop.get('Key Amenities')}")
            print(f"Nearby: {prop.get('Nearby Developments')}")
            print(f"Ideal For: {prop.get('Ideal For')}")
            print(f"Payment: {prop.get('Payment Feasibility Plans')}")
            print(f"\nWHY THIS MATCHES:")
            for criterion in match.matching_criteria:
                print(f"  + {criterion}")
            if match.non_matching_criteria:
                print(f"\nIMPORTANT NOTES:")
                for criterion in match.non_matching_criteria:
                    print(f"  - {criterion}")
            print(f"\nEXPLANATION: {match.explanation}")

    def generate_report(self, profile: CustomerProfile, matches: List[PropertyMatch]) -> Dict[str, Any]:
        """Generate a comprehensive report"""
        return {
            'timestamp': datetime.now().isoformat(),
            'customer_profile': profile.to_dict(),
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

    def save_report(self, report: Dict[str, Any], customer_name: str):
        """Save report to file"""
        # Create output directory
        os.makedirs('output', exist_ok=True)

        # Generate filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        safe_name = "".join(c for c in customer_name if c.isalnum() or c in (' ', '-', '_')).strip()
        filename = f"output/report_{safe_name}_{timestamp}.json"

        # Save JSON report
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        # Also save a readable text version
        text_filename = filename.replace('.json', '.txt')
        with open(text_filename, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("BANGALORE REAL ESTATE - PROPERTY MATCHING REPORT\n")
            f.write("="*70 + "\n\n")
            f.write(f"Generated: {report['timestamp']}\n")
            f.write(f"Customer: {customer_name}\n\n")

            f.write("CUSTOMER REQUIREMENTS:\n")
            f.write("-"*70 + "\n")
            profile = CustomerProfile.from_dict(report['customer_profile'])
            if profile.raw_input:
                f.write(profile.raw_input + "\n\n")

            f.write("\nMATCHED PROPERTIES:\n")
            f.write("="*70 + "\n")
            for match_data in report['matches']:
                prop = match_data['property']
                f.write(f"\n{match_data['rank']}. {prop.get('Project Name')} - {match_data['match_score']}% Match\n")
                f.write(f"   Location: {prop.get('Location')}, {prop.get('Region')}\n")
                f.write(f"   Type: {prop.get('Project Type')}\n")
                f.write(f"   Price: {prop.get('Price per sqft (Enriched)')}\n")
                f.write(f"   Status: {prop.get('Project Status')}\n")
                f.write(f"   Explanation: {match_data['explanation']}\n")
                f.write("\n")

        print(f"\nReports saved:")
        print(f"  - JSON: {filename}")
        print(f"  - Text: {text_filename}")


def main():
    """Main entry point"""
    app = RealEstateMatchingApp()

    # Check if running with command line arguments
    if len(sys.argv) > 1:
        # Use command line input
        customer_input = " ".join(sys.argv[1:])
        app.process_from_text(customer_input)
    else:
        # Run interactive mode
        app.run_interactive()


if __name__ == "__main__":
    main()
