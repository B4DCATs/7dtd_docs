#!/usr/bin/env python3
"""
XML Index Extractor for 7 Days to Die Mods
==========================================

This script analyzes XML files from 7D2D mods and extracts:
- All item/block/recipe names
- XPath structures
- Dependencies and references
- Generates a searchable index

Usage:
    python3 extract_xml_index.py /path/to/mod/Config/
    python3 extract_xml_index.py /path/to/game/Data/Config/
    python3 extract_xml_index.py single_file.xml
"""

import os
import sys
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Set
from collections import defaultdict


class XMLIndexExtractor:
    def __init__(self):
        self.items = set()
        self.blocks = set()
        self.recipes = set()
        self.lootgroups = set()
        self.xpath_operations = []
        self.file_stats = {}
        
    def parse_file(self, filepath: Path) -> Dict:
        """Parse a single XML file and extract information"""
        print(f"Parsing: {filepath.name}")
        
        stats = {
            'file': str(filepath),
            'items': [],
            'blocks': [],
            'recipes': [],
            'lootgroups': [],
            'xpath_ops': [],
            'errors': []
        }
        
        try:
            tree = ET.parse(filepath)
            root = tree.getroot()
            
            # Check if it's a configs file (modlet style)
            if root.tag == 'configs':
                self._parse_configs(root, stats)
            # Or direct data files (game style)
            else:
                self._parse_direct(root, stats, filepath.name)
                
        except ET.ParseError as e:
            stats['errors'].append(f"XML Parse Error: {e}")
        except Exception as e:
            stats['errors'].append(f"Error: {e}")
            
        return stats
    
    def _parse_configs(self, root, stats):
        """Parse configs-style XML (modlets with XPath)"""
        for child in root:
            # Record XPath operations
            if 'xpath' in child.attrib:
                xpath = child.attrib['xpath']
                stats['xpath_ops'].append({
                    'operation': child.tag,
                    'xpath': xpath
                })
                self.xpath_operations.append({
                    'operation': child.tag,
                    'xpath': xpath,
                    'file': stats['file']
                })
                
                # Extract target information from xpath
                self._extract_from_xpath(xpath, stats)
            
            # Some configs also contain direct definitions
            self._parse_element_recursive(child, stats)
    
    def _parse_direct(self, root, stats, filename):
        """Parse direct XML files (game data files)"""
        # Determine file type from filename
        file_lower = filename.lower()
        
        if 'item' in file_lower:
            for item in root.findall('.//item'):
                name = item.get('name')
                if name:
                    self.items.add(name)
                    stats['items'].append(name)
        
        elif 'block' in file_lower:
            for block in root.findall('.//block'):
                name = block.get('name')
                if name:
                    self.blocks.add(name)
                    stats['blocks'].append(name)
        
        elif 'recipe' in file_lower:
            for recipe in root.findall('.//recipe'):
                name = recipe.get('name')
                if name:
                    self.recipes.add(name)
                    stats['recipes'].append(name)
        
        elif 'loot' in file_lower:
            for lootgroup in root.findall('.//lootgroup'):
                name = lootgroup.get('name')
                if name:
                    self.lootgroups.add(name)
                    stats['lootgroups'].append(name)
        
        # Also check all elements recursively
        self._parse_element_recursive(root, stats)
    
    def _parse_element_recursive(self, element, stats):
        """Recursively parse elements to find named items"""
        if element.tag == 'item' and 'name' in element.attrib:
            name = element.attrib['name']
            self.items.add(name)
            if name not in stats['items']:
                stats['items'].append(name)
        
        elif element.tag == 'block' and 'name' in element.attrib:
            name = element.attrib['name']
            self.blocks.add(name)
            if name not in stats['blocks']:
                stats['blocks'].append(name)
        
        elif element.tag == 'recipe' and 'name' in element.attrib:
            name = element.attrib['name']
            self.recipes.add(name)
            if name not in stats['recipes']:
                stats['recipes'].append(name)
        
        elif element.tag == 'lootgroup' and 'name' in element.attrib:
            name = element.attrib['name']
            self.lootgroups.add(name)
            if name not in stats['lootgroups']:
                stats['lootgroups'].append(name)
        
        # Recurse into children
        for child in element:
            self._parse_element_recursive(child, stats)
    
    def _extract_from_xpath(self, xpath: str, stats):
        """Extract item/block/recipe names from XPath expressions"""
        # Simple extraction of [@name='something'] patterns
        import re
        
        # Match patterns like [@name='itemName']
        matches = re.findall(r"@name='([^']+)'", xpath)
        matches += re.findall(r'@name="([^"]+)"', xpath)
        
        for match in matches:
            # Try to determine type from xpath
            if '/items/item' in xpath:
                self.items.add(match)
                stats['items'].append(match)
            elif '/blocks/block' in xpath:
                self.blocks.add(match)
                stats['blocks'].append(match)
            elif '/recipes/recipe' in xpath:
                self.recipes.add(match)
                stats['recipes'].append(match)
            elif '/loot' in xpath:
                self.lootgroups.add(match)
                stats['lootgroups'].append(match)
    
    def scan_directory(self, directory: Path) -> List[Dict]:
        """Scan entire directory for XML files"""
        all_stats = []
        
        xml_files = list(directory.rglob('*.xml'))
        
        if not xml_files:
            print(f"No XML files found in {directory}")
            return all_stats
        
        print(f"Found {len(xml_files)} XML files")
        
        for xml_file in xml_files:
            stats = self.parse_file(xml_file)
            all_stats.append(stats)
            self.file_stats[str(xml_file)] = stats
        
        return all_stats
    
    def generate_report(self) -> Dict:
        """Generate comprehensive report"""
        report = {
            'summary': {
                'total_items': len(self.items),
                'total_blocks': len(self.blocks),
                'total_recipes': len(self.recipes),
                'total_lootgroups': len(self.lootgroups),
                'total_xpath_operations': len(self.xpath_operations),
                'files_processed': len(self.file_stats)
            },
            'items': sorted(list(self.items)),
            'blocks': sorted(list(self.blocks)),
            'recipes': sorted(list(self.recipes)),
            'lootgroups': sorted(list(self.lootgroups)),
            'xpath_operations': self.xpath_operations,
            'file_stats': self.file_stats
        }
        
        return report
    
    def print_summary(self):
        """Print a human-readable summary"""
        print("\n" + "="*60)
        print("XML INDEX EXTRACTION SUMMARY")
        print("="*60)
        print(f"Files processed: {len(self.file_stats)}")
        print(f"Items found: {len(self.items)}")
        print(f"Blocks found: {len(self.blocks)}")
        print(f"Recipes found: {len(self.recipes)}")
        print(f"Loot groups found: {len(self.lootgroups)}")
        print(f"XPath operations: {len(self.xpath_operations)}")
        
        if self.items:
            print(f"\nSample items: {', '.join(list(self.items)[:5])}")
        if self.blocks:
            print(f"Sample blocks: {', '.join(list(self.blocks)[:5])}")
        if self.recipes:
            print(f"Sample recipes: {', '.join(list(self.recipes)[:5])}")
        
        print("="*60 + "\n")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 extract_xml_index.py <path_to_xml_or_directory>")
        print("\nExamples:")
        print("  python3 extract_xml_index.py /path/to/mod/Config/")
        print("  python3 extract_xml_index.py items.xml")
        sys.exit(1)
    
    target_path = Path(sys.argv[1])
    
    if not target_path.exists():
        print(f"Error: Path does not exist: {target_path}")
        sys.exit(1)
    
    extractor = XMLIndexExtractor()
    
    # Determine if it's a file or directory
    if target_path.is_file():
        stats = extractor.parse_file(target_path)
        extractor.file_stats[str(target_path)] = stats
    elif target_path.is_dir():
        extractor.scan_directory(target_path)
    else:
        print(f"Error: Invalid path: {target_path}")
        sys.exit(1)
    
    # Generate and save report
    report = extractor.generate_report()
    
    # Save to JSON
    output_file = "xml_index.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    print(f"\n✓ Index saved to: {output_file}")
    
    # Print summary
    extractor.print_summary()
    
    # Print errors if any
    errors_found = False
    for filepath, stats in extractor.file_stats.items():
        if stats['errors']:
            if not errors_found:
                print("ERRORS ENCOUNTERED:")
                errors_found = True
            print(f"\n{filepath}:")
            for error in stats['errors']:
                print(f"  - {error}")


if __name__ == "__main__":
    main()

