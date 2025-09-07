#!/usr/bin/env python3
"""
Local Code Indexer
Basic local indexing for Cursor optimization
"""

import os
import json
import sqlite3
from pathlib import Path
from typing import Dict, List, Any

class LocalCodeIndexer:
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).resolve()
        self.db_path = self.project_path / ".cursor_index.db"
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("CREATE TABLE IF NOT EXISTS files (id INTEGER PRIMARY KEY, path TEXT UNIQUE, content_hash TEXT, last_modified REAL, file_type TEXT, size INTEGER)")
        cursor.execute("CREATE TABLE IF NOT EXISTS symbols (id INTEGER PRIMARY KEY, file_id INTEGER, name TEXT, type TEXT, line_number INTEGER, content TEXT, FOREIGN KEY (file_id) REFERENCES files (id))")
        
        conn.commit()
        conn.close()
    
    def index_project(self):
        """Index entire project"""
        print("🔍 Indexing project...")
        
        for file_path in self.project_path.rglob("*"):
            if self.should_index_file(file_path):
                self.index_file(file_path)
        
        print("✅ Project indexed successfully!")
    
    def should_index_file(self, file_path: Path) -> bool:
        """Check if file should be indexed"""
        if not file_path.is_file():
            return False
        
        skip_extensions = {'.pyc', '.pyo', '.log', '.tmp', '.cache', '.db'}
        if file_path.suffix in skip_extensions:
            return False
        
        skip_dirs = {'.git', '__pycache__', 'node_modules', '.venv', 'build', 'dist'}
        if any(part in skip_dirs for part in file_path.parts):
            return False
        
        return True
    
    def index_file(self, file_path: Path):
        """Index a single file"""
        try:
            content = file_path.read_text(encoding='utf-8')
            content_hash = str(hash(content))
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("SELECT id, content_hash FROM files WHERE path = ?", (str(file_path.relative_to(self.project_path)),))
            result = cursor.fetchone()
            
            if result and result[1] == content_hash:
                conn.close()
                return
            
            cursor.execute("INSERT OR REPLACE INTO files (path, content_hash, last_modified, file_type, size) VALUES (?, ?, ?, ?, ?)", 
                         (str(file_path.relative_to(self.project_path)), content_hash, file_path.stat().st_mtime, file_path.suffix, file_path.stat().st_size))
            
            file_id = cursor.lastrowid
            symbols = self.extract_symbols(content, file_path.suffix)
            
            for symbol in symbols:
                cursor.execute("INSERT INTO symbols (file_id, name, type, line_number, content) VALUES (?, ?, ?, ?, ?)", 
                             (file_id, symbol['name'], symbol['type'], symbol['line'], symbol['content']))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"❌ Error indexing {file_path}: {e}")
    
    def extract_symbols(self, content: str, file_ext: str) -> List[Dict]:
        """Extract symbols from file content"""
        symbols = []
        lines = content.split('\n')
        
        for i, line in enumerate(lines, 1):
            line = line.strip()
            
            if line.startswith('class ') or line.startswith('struct '):
                symbols.append({
                    'name': line.split()[1].split(':')[0].split('<')[0],
                    'type': 'class' if 'class' in line else 'struct',
                    'line': i,
                    'content': line
                })
            elif line.startswith('func '):
                func_name = line.split('(')[0].split()[-1]
                symbols.append({
                    'name': func_name,
                    'type': 'function',
                    'line': i,
                    'content': line
                })
        
        return symbols
    
    def search_symbols(self, query: str, symbol_type: str = None) -> List[Dict]:
        """Search for symbols in indexed code"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if symbol_type:
            cursor.execute("SELECT s.name, s.type, s.line_number, s.content, f.path FROM symbols s JOIN files f ON s.file_id = f.id WHERE s.name LIKE ? AND s.type = ? ORDER BY s.name", (f'%{query}%', symbol_type))
        else:
            cursor.execute("SELECT s.name, s.type, s.line_number, s.content, f.path FROM symbols s JOIN files f ON s.file_id = f.id WHERE s.name LIKE ? ORDER BY s.name", (f'%{query}%',))
        
        results = []
        for row in cursor.fetchall():
            results.append({
                'name': row[0],
                'type': row[1],
                'line': row[2],
                'content': row[3],
                'file': row[4]
            })
        
        conn.close()
        return results

def main():
    """Main function for CLI usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Local Code Indexer')
    parser.add_argument('--project', default='.', help='Project path to index')
    parser.add_argument('--search', help='Search for symbols')
    parser.add_argument('--type', help='Symbol type to search for')
    
    args = parser.parse_args()
    
    indexer = LocalCodeIndexer(args.project)
    
    if args.search:
        results = indexer.search_symbols(args.search, args.type)
        for result in results:
            print(f"{result['type']}: {result['name']} in {result['file']}:{result['line']}")
    else:
        indexer.index_project()

if __name__ == "__main__":
    main()
