#!/usr/bin/env python3
"""
Documentation Search Tool
=========================

Searches through local documentation for specific terms or patterns.

Usage:
    python3 search_docs.py "search term"
    python3 search_docs.py "search term" --type xml
    python3 search_docs.py "search term" --case-sensitive
"""

import os
import sys
import re
import argparse
from pathlib import Path
from typing import List, Dict, Tuple


class DocSearcher:
    def __init__(self, docs_root: Path, case_sensitive: bool = False):
        self.docs_root = docs_root
        self.case_sensitive = case_sensitive
        self.results: List[Dict] = []
    
    def search(self, query: str, file_types: List[str] = None) -> List[Dict]:
        """
        Search for query in documentation files
        
        Args:
            query: Search term or regex pattern
            file_types: List of file extensions to search (e.g., ['md', 'txt'])
        
        Returns:
            List of search results with file, line number, and context
        """
        if file_types is None:
            file_types = ['md', 'txt', 'html', 'xml', 'json']
        
        # Compile regex pattern
        flags = 0 if self.case_sensitive else re.IGNORECASE
        try:
            pattern = re.compile(query, flags)
        except re.error as e:
            print(f"Invalid regex pattern: {e}")
            sys.exit(1)
        
        # Search through files
        for file_type in file_types:
            for filepath in self.docs_root.rglob(f'*.{file_type}'):
                self._search_file(filepath, pattern)
        
        return self.results
    
    def _search_file(self, filepath: Path, pattern: re.Pattern):
        """Search within a single file"""
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
            
            for line_num, line in enumerate(lines, start=1):
                matches = pattern.finditer(line)
                
                for match in matches:
                    # Get context (surrounding lines)
                    context_before = lines[max(0, line_num-3):line_num-1]
                    context_after = lines[line_num:min(len(lines), line_num+2)]
                    
                    self.results.append({
                        'file': str(filepath.relative_to(self.docs_root)),
                        'line': line_num,
                        'column': match.start(),
                        'matched_text': match.group(),
                        'line_content': line.strip(),
                        'context_before': [l.strip() for l in context_before],
                        'context_after': [l.strip() for l in context_after]
                    })
        
        except Exception as e:
            # Silently skip files that can't be read
            pass
    
    def print_results(self, max_results: int = None):
        """Print search results in a readable format"""
        if not self.results:
            print("No results found.")
            return
        
        print(f"\n{'='*60}")
        print(f"Found {len(self.results)} result(s)")
        print(f"{'='*60}\n")
        
        results_to_show = self.results[:max_results] if max_results else self.results
        
        for i, result in enumerate(results_to_show, start=1):
            print(f"{i}. {result['file']}:{result['line']}:{result['column']}")
            print(f"   Matched: '{result['matched_text']}'")
            print(f"   Line: {result['line_content']}")
            
            if result['context_before']:
                print(f"   ...")
                for ctx in result['context_before'][-2:]:
                    if ctx:
                        print(f"   {ctx}")
            
            print(f"   >>> {result['line_content']}")
            
            if result['context_after']:
                for ctx in result['context_after'][:2]:
                    if ctx:
                        print(f"   {ctx}")
                print(f"   ...")
            
            print()
        
        if max_results and len(self.results) > max_results:
            print(f"... and {len(self.results) - max_results} more result(s)\n")


def main():
    parser = argparse.ArgumentParser(
        description='Search through 7D2D modding documentation',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 search_docs.py "XPath"
  python3 search_docs.py "Harmony patch" --type md
  python3 search_docs.py "ModInfo\\.xml" --case-sensitive
  python3 search_docs.py "DamageEntity" --max-results 10
        """
    )
    
    parser.add_argument('query', help='Search term or regex pattern')
    parser.add_argument('--type', nargs='+', default=['md', 'txt', 'html', 'xml'],
                       help='File types to search (default: md txt html xml)')
    parser.add_argument('--case-sensitive', action='store_true',
                       help='Case sensitive search')
    parser.add_argument('--max-results', type=int, default=20,
                       help='Maximum number of results to display (default: 20)')
    parser.add_argument('--docs-root', type=str, default='.',
                       help='Root directory to search (default: current directory)')
    
    args = parser.parse_args()
    
    # Determine docs root
    docs_root = Path(args.docs_root).absolute()
    
    if not docs_root.exists():
        print(f"Error: Documentation root does not exist: {docs_root}")
        sys.exit(1)
    
    # Perform search
    searcher = DocSearcher(docs_root, case_sensitive=args.case_sensitive)
    results = searcher.search(args.query, file_types=args.type)
    
    # Print results
    searcher.print_results(max_results=args.max_results)
    
    # Save to file if many results
    if len(results) > args.max_results:
        output_file = "search_results.json"
        import json
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2)
        print(f"Full results saved to: {output_file}\n")


if __name__ == "__main__":
    main()

