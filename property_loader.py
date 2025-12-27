"""
Property Data Loader Module
Handles loading and preprocessing of property data from Excel file
"""

import pandas as pd
import json
from typing import List, Dict, Any
import re


class PropertyLoader:
    def __init__(self, excel_path: str = 'banglore_pools.xlsx'):
        """Initialize the property loader with Excel file path"""
        self.excel_path = excel_path
        self.properties = []
        self.load_properties()

    def load_properties(self):
        """Load properties from Excel file"""
        df = pd.read_excel(self.excel_path)
        self.properties = df.to_dict(orient='records')
        print(f"Loaded {len(self.properties)} properties from {self.excel_path}")

    def extract_price_range(self, price_str: str) -> Dict[str, float]:
        """Extract min and max price from price string (e.g., '~₹9,000' or '~₹7,500 - ₹8,000')"""
        if not price_str or pd.isna(price_str):
            return {'min': 0, 'max': 0}

        # Remove currency symbol and commas
        clean_str = price_str.replace('₹', '').replace(',', '').replace('~', '').strip()

        # Check if it's a range
        if '-' in clean_str:
            parts = clean_str.split('-')
            try:
                min_price = float(parts[0].strip())
                max_price = float(parts[1].strip())
                return {'min': min_price, 'max': max_price}
            except:
                return {'min': 0, 'max': 0}
        else:
            # Single price value
            try:
                price = float(clean_str)
                return {'min': price, 'max': price}
            except:
                return {'min': 0, 'max': 0}

    def get_all_properties(self) -> List[Dict[str, Any]]:
        """Get all properties"""
        return self.properties

    def get_properties_by_region(self, region: str) -> List[Dict[str, Any]]:
        """Filter properties by region"""
        return [p for p in self.properties if region.lower() in str(p.get('Region', '')).lower()]

    def get_properties_by_location(self, location: str) -> List[Dict[str, Any]]:
        """Filter properties by location"""
        return [p for p in self.properties if location.lower() in str(p.get('Location', '')).lower()]

    def get_properties_by_price_range(self, min_price: float, max_price: float) -> List[Dict[str, Any]]:
        """Filter properties by price per sqft range"""
        filtered = []
        for prop in self.properties:
            price_info = self.extract_price_range(prop.get('Price per sqft (Enriched)', ''))
            prop_avg = (price_info['min'] + price_info['max']) / 2
            if prop_avg > 0 and min_price <= prop_avg <= max_price:
                filtered.append(prop)
        return filtered

    def get_property_summary(self, property_dict: Dict[str, Any]) -> str:
        """Generate a human-readable summary of a property"""
        summary = f"""
Property: {property_dict.get('Project Name', 'N/A')}
Developer: {property_dict.get('Developer', 'N/A')}
Location: {property_dict.get('Location', 'N/A')}, {property_dict.get('Region', 'N/A')}
Type: {property_dict.get('Project Type', 'N/A')}
Price: {property_dict.get('Price per sqft (Enriched)', 'N/A')} per sqft
Status: {property_dict.get('Project Status', 'N/A')}
Amenities: {property_dict.get('Key Amenities', 'N/A')}
Nearby: {property_dict.get('Nearby Developments', 'N/A')}
Ideal For: {property_dict.get('Ideal For', 'N/A')}
Payment Plans: {property_dict.get('Payment Feasibility Plans', 'N/A')}
RERA: {property_dict.get('RERA Status (Enriched)', 'N/A')}
"""
        return summary.strip()

    def get_unique_regions(self) -> List[str]:
        """Get list of unique regions"""
        regions = set()
        for prop in self.properties:
            region = prop.get('Region', '')
            if region:
                regions.add(region)
        return sorted(list(regions))

    def get_unique_locations(self) -> List[str]:
        """Get list of unique locations"""
        locations = set()
        for prop in self.properties:
            location = prop.get('Location', '')
            if location:
                locations.add(location)
        return sorted(list(locations))

    def save_to_json(self, output_path: str = 'properties_data.json'):
        """Save properties to JSON file"""
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump({
                'total_properties': len(self.properties),
                'properties': self.properties
            }, f, indent=2, ensure_ascii=False)
        print(f"Properties saved to {output_path}")


if __name__ == "__main__":
    # Test the property loader
    loader = PropertyLoader()
    print(f"\nTotal properties: {len(loader.get_all_properties())}")
    print(f"\nUnique regions: {loader.get_unique_regions()}")
    print(f"\nSample property:")
    print(loader.get_property_summary(loader.get_all_properties()[0]))
