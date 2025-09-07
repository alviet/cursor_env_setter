#!/usr/bin/env python3
"""
Cursor Helper
Basic helper utilities for Cursor optimization
"""

import json
import subprocess
from pathlib import Path
from local_indexer import LocalCodeIndexer

class CursorHelper:
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).resolve()
        self.indexer = LocalCodeIndexer(project_path)
        self.context_file = self.project_path / ".cursor_context.json"
    
    def generate_context_summary(self):
        """Generate a comprehensive context summary for Cursor"""
        print("🔍 Generating context summary...")
        
        self.indexer.index_project()
        
        structure = self.get_project_structure()
        symbols = self.get_key_symbols()
        
        context = {
            "project_name": self.project_path.name,
            "structure": structure,
            "key_symbols": symbols,
            "file_count": len(list(self.project_path.rglob("*.py"))),
            "total_lines": self.count_total_lines()
        }
        
        with open(self.context_file, 'w') as f:
            json.dump(context, f, indent=2)
        
        print("✅ Context summary generated!")
        return context
    
    def get_project_structure(self):
        """Get project directory structure"""
        structure = {}
        
        for item in self.project_path.rglob("*"):
            if item.is_file() and item.suffix in ['.py', '.js', '.ts', '.swift', '.java', '.cs']:
                rel_path = item.relative_to(self.project_path)
                parts = list(rel_path.parts)
                
                current = structure
                for part in parts[:-1]:
                    if part not in current:
                        current[part] = {}
                    current = current[part]
                
                current[parts[-1]] = {
                    "type": "file",
                    "size": item.stat().st_size,
                    "modified": item.stat().st_mtime
                }
        
        return structure
    
    def get_key_symbols(self):
        """Get key symbols from the project"""
        symbols = {
            "classes": [],
            "structs": [],
            "functions": [],
            "enums": []
        }
        
        for symbol_type in symbols.keys():
            results = self.indexer.search_symbols("", symbol_type)
            symbols[symbol_type] = results[:10]
        
        return symbols
    
    def count_total_lines(self):
        """Count total lines of code"""
        total_lines = 0
        for file_path in self.project_path.rglob("*.py"):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    total_lines += len(f.readlines())
            except:
                pass
        return total_lines
    
    def search_code(self, query: str, file_type: str = None):
        """Search code with local indexing"""
        results = self.indexer.search_symbols(query, file_type)
        
        print(f"🔍 Found {len(results)} results for '{query}':")
        for result in results:
            print(f"  {result['type']}: {result['name']} in {result['file']}:{result['line']}")
        
        return results

def main():
    """CLI interface"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Cursor Helper')
    parser.add_argument('--project', default='.', help='Project path')
    parser.add_argument('--context', action='store_true', help='Generate context summary')
    parser.add_argument('--search', help='Search for code')
    
    args = parser.parse_args()
    
    helper = CursorHelper(args.project)
    
    if args.context:
        helper.generate_context_summary()
    elif args.search:
        helper.search_code(args.search)
    else:
        print("Use --help for available options")

if __name__ == "__main__":
    main()
