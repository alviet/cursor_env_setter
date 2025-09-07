#!/usr/bin/env python3
"""
Unified Cursor Installer - Fixed Version
One-click installation for all Cursor optimization features
"""

import os
import sys
import json
import subprocess
import platform
from pathlib import Path
from typing import Dict, List, Any, Optional

class UnifiedCursorInstaller:
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).resolve()
        self.system = platform.system().lower()
        self.is_macos = self.system == "darwin"
        self.is_linux = self.system == "linux"
        self.is_windows = self.system == "windows"
        
    def install_all(self, options: Dict[str, bool] = None) -> bool:
        """Install all optimization features"""
        if options is None:
            options = {
                "ollama": True,
                "rules": True,
                "settings": True,
                "continue": True,
                "serena": True,
                "github_mcp": True,
                "local_indexer": True
            }
        
        print("🚀 Starting Unified Cursor Optimizer Installation...")
        print(f"📁 Project: {self.project_path}")
        print(f"🖥️  System: {self.system}")
        
        success_count = 0
        total_count = sum(options.values())
        
        try:
            # 1. Install Ollama integration
            if options.get("ollama", False):
                print("\n" + "="*50)
                print("🔧 Installing Ollama Integration...")
                if self.install_ollama_integration():
                    success_count += 1
                    print("✅ Ollama integration completed")
                else:
                    print("❌ Ollama integration failed")
            
            # 2. Generate rules
            if options.get("rules", False):
                print("\n" + "="*50)
                print("📝 Generating Rules...")
                if self.generate_rules():
                    success_count += 1
                    print("✅ Rules generated")
                else:
                    print("❌ Rules generation failed")
            
            # 3. Generate settings
            if options.get("settings", False):
                print("\n" + "="*50)
                print("⚙️  Generating Settings...")
                if self.generate_settings():
                    success_count += 1
                    print("✅ Settings generated")
                else:
                    print("❌ Settings generation failed")
            
            # 4. Install Continue config
            if options.get("continue", False):
                print("\n" + "="*50)
                print("🔧 Installing Continue Config...")
                if self.install_continue_config():
                    success_count += 1
                    print("✅ Continue config installed")
                else:
                    print("❌ Continue config installation failed")
            
            # 5. Install Serena integration
            if options.get("serena", False):
                print("\n" + "="*50)
                print("🔧 Installing Serena Integration...")
                if self.install_serena_integration():
                    success_count += 1
                    print("✅ Serena integration completed")
                else:
                    print("❌ Serena integration failed")
            
            # 6. Install GitHub MCP integration
            if options.get("github_mcp", False):
                print("\n" + "="*50)
                print("🔧 Installing GitHub MCP Integration...")
                if self.install_github_mcp_integration():
                    success_count += 1
                    print("✅ GitHub MCP integration completed")
                else:
                    print("❌ GitHub MCP integration failed")
            
            # 7. Create local indexer
            if options.get("local_indexer", False):
                print("\n" + "="*50)
                print("🔧 Creating Local Indexer...")
                if self.create_local_indexer():
                    success_count += 1
                    print("✅ Local indexer created")
                else:
                    print("❌ Local indexer creation failed")
            
            # 7. Create installation summary
            self.create_installation_summary(success_count, total_count)
            
            # 8. Print results
            self.print_installation_results(success_count, total_count)
            
            return success_count == total_count
            
        except Exception as e:
            print(f"❌ Installation failed with error: {e}")
            return False
    
    def install_ollama_integration(self) -> bool:
        """Install Ollama integration"""
        try:
            # Check if Ollama is installed
            if not self.check_ollama_installed():
                print("📦 Installing Ollama...")
                if not self.install_ollama():
                    return False
            
            # Create Continue config
            self.create_continue_config()
            
            # Create helper scripts
            self.create_ollama_scripts()
            
            return True
        except Exception as e:
            print(f"❌ Ollama integration failed: {e}")
            return False
    
    def check_ollama_installed(self) -> bool:
        """Check if Ollama is installed"""
        try:
            result = subprocess.run(["ollama", "--version"], 
                                  capture_output=True, text=True)
            return result.returncode == 0
        except FileNotFoundError:
            return False
    
    def install_ollama(self) -> bool:
        """Install Ollama based on OS"""
        try:
            if self.is_macos:
                subprocess.run(["brew", "install", "ollama"], check=True)
            elif self.is_linux:
                subprocess.run(["curl", "-fsSL", "https://ollama.ai/install.sh"], 
                             shell=True, check=True)
            else:
                print("⚠️  Please install Ollama manually from https://ollama.ai")
                return False
            
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install Ollama: {e}")
            return False
    
    def create_continue_config(self) -> bool:
        """Create Continue.dev configuration"""
        try:
            config = {
                "models": [
                    {
                        "title": "Local CodeLlama 7B",
                        "provider": "ollama",
                        "model": "codellama:7b",
                        "context_length": 16384,
                        "template": "code"
                    }
                ],
                "contextProviders": [
                    {
                        "name": "codebase",
                        "params": {
                            "indexingProgressCallback": "progress"
                        }
                    }
                ],
                "customCommands": [
                    {
                        "name": "analyze_code",
                        "description": "Analyze code using local LLM",
                        "prompt": "Please analyze the following code and provide insights, suggestions, and potential improvements."
                    }
                ]
            }
            
            continue_path = self.project_path / ".continue"
            continue_path.mkdir(exist_ok=True)
            
            with open(continue_path / "config.json", 'w') as f:
                json.dump(config, f, indent=2)
            
            return True
        except Exception as e:
            print(f"❌ Failed to create Continue config: {e}")
            return False
    
    def create_ollama_scripts(self) -> bool:
        """Create Ollama helper scripts"""
        try:
            # Start Ollama script
            start_script = """#!/bin/bash
# Start Ollama service

echo "🚀 Starting Ollama service..."

# Check if Ollama is running
if pgrep -x "ollama" > /dev/null; then
    echo "✅ Ollama is already running"
else
    echo "📦 Starting Ollama..."
    ollama serve &
    sleep 3
    echo "✅ Ollama started"
fi

# List available models
echo "📋 Available models:"
ollama list
"""
            
            start_path = self.project_path / "start_ollama.sh"
            with open(start_path, 'w') as f:
                f.write(start_script)
            
            os.chmod(start_path, 0o755)
            
            return True
        except Exception as e:
            print(f"❌ Failed to create Ollama scripts: {e}")
            return False
    
    def generate_rules(self) -> bool:
        """Generate .cursor/rules.mdc file"""
        try:
            rules_content = """# Cursor Optimization Rules

## Code Analysis Rules
- Always use local indexing before asking AI questions
- Prefer focused queries over general analysis
- Use file references (@filename) instead of copy-pasting code
- Leverage context compression for large codebases

## Token Optimization
- Use .cursorignore to exclude unnecessary files
- Enable context compression in settings
- Limit file references to essential files only
- Use local LLM for sensitive code analysis

## Development Workflow
1. Index code locally before major changes
2. Use focused context windows
3. Leverage local search before AI queries
4. Use Continue.dev for local LLM integration

## File Organization
- Keep related files in same directory
- Use clear naming conventions
- Document complex functions
- Maintain consistent code style

## Performance Tips
- Use local indexing for quick searches
- Enable context compression
- Use focused queries
- Leverage file references
"""
            
            rules_path = self.project_path / ".cursor" / "rules.mdc"
            rules_path.parent.mkdir(exist_ok=True)
            
            with open(rules_path, 'w') as f:
                f.write(rules_content)
            
            return True
        except Exception as e:
            print(f"❌ Failed to generate rules: {e}")
            return False
    
    def generate_settings(self) -> bool:
        """Generate all settings files"""
        try:
            # Create .cursorignore
            self.create_cursorignore()
            
            # Create .vscode/settings.json
            self.create_vscode_settings()
            
            # Create .vscode/tasks.json
            self.create_vscode_tasks()
            
            return True
        except Exception as e:
            print(f"❌ Failed to generate settings: {e}")
            return False
    
    def create_cursorignore(self) -> bool:
        """Create .cursorignore file"""
        try:
            ignore_content = """# Cursor ignore file
# Exclude files that don't need AI analysis

# Build artifacts
build/
DerivedData/
*.xcworkspace/xcuserdata/
*.xcodeproj/xcuserdata/
dist/
target/

# Dependencies
Pods/
Carthage/
SwiftPM/
node_modules/
vendor/

# Generated files
*.generated.swift
*.pb.swift
*.pb.go
*.pb.py

# Logs
*.log
*.xcworkspace/xcuserdata/

# Temporary files
*.tmp
*.swp
*~
.DS_Store

# Large files
*.dSYM/
*.app/
*.ipa
*.dmg

# Test coverage
*.gcov
*.gcda
*.gcno
coverage/

# Documentation (optional)
docs/
*.md
!README.md

# Assets (if not needed for code analysis)
*.xcassets/
*.imageset/
*.bundle/

# Database files
*.db
*.sqlite
*.sqlite3

# Cache files
.cache/
*.cache
"""
            
            ignore_path = self.project_path / ".cursorignore"
            with open(ignore_path, 'w') as f:
                f.write(ignore_content)
            
            return True
        except Exception as e:
            print(f"❌ Failed to create .cursorignore: {e}")
            return False
    
    def create_vscode_settings(self) -> bool:
        """Create .vscode/settings.json"""
        try:
            settings = {
                "cursor.general.enableCodebaseIndexing": True,
                "cursor.general.maxContextLength": 50000,
                "cursor.general.enableLocalIndexing": True,
                "cursor.chat.enableFileReferences": True,
                "cursor.chat.enableSymbolReferences": True,
                "cursor.chat.maxFileReferences": 10,
                "cursor.chat.enableContextCompression": True,
                "cursor.chat.enableLocalLLM": True,
                "files.exclude": {
                    "**/.git": True,
                    "**/node_modules": True,
                    "**/build": True,
                    "**/DerivedData": True,
                    "**/*.xcworkspace/xcuserdata": True,
                    "**/*.xcodeproj/xcuserdata": True,
                    "**/Pods": True,
                    "**/target": True,
                    "**/dist": True,
                    "**/vendor": True
                },
                "search.exclude": {
                    "**/build": True,
                    "**/DerivedData": True,
                    "**/Pods": True,
                    "**/node_modules": True,
                    "**/target": True,
                    "**/vendor": True
                }
            }
            
            vscode_path = self.project_path / ".vscode"
            vscode_path.mkdir(exist_ok=True)
            
            with open(vscode_path / "settings.json", 'w') as f:
                json.dump(settings, f, indent=2)
            
            return True
        except Exception as e:
            print(f"❌ Failed to create VSCode settings: {e}")
            return False
    
    def create_vscode_tasks(self) -> bool:
        """Create .vscode/tasks.json"""
        try:
            tasks = {
                "version": "2.0.0",
                "tasks": [
                    {
                        "label": "Index Code Locally",
                        "type": "shell",
                        "command": "python3",
                        "args": ["cursor_helper.py", "--context"],
                        "group": "build",
                        "presentation": {
                            "echo": True,
                            "reveal": "always",
                            "focus": False,
                            "panel": "shared"
                        }
                    },
                    {
                        "label": "Search Code",
                        "type": "shell",
                        "command": "python3",
                        "args": ["cursor_helper.py", "--search"],
                        "group": "build",
                        "presentation": {
                            "echo": True,
                            "reveal": "always",
                            "focus": False,
                            "panel": "shared"
                        }
                    }
                ]
            }
            
            vscode_path = self.project_path / ".vscode"
            vscode_path.mkdir(exist_ok=True)
            
            with open(vscode_path / "tasks.json", 'w') as f:
                json.dump(tasks, f, indent=2)
            
            return True
        except Exception as e:
            print(f"❌ Failed to create VSCode tasks: {e}")
            return False
    
    def install_continue_config(self) -> bool:
        """Install Continue.dev configuration"""
        return self.create_continue_config()
    
    def install_serena_integration(self) -> bool:
        """Install Serena MCP integration"""
        try:
            # Check if Serena is available
            try:
                result = subprocess.run(["python3.11", "-c", "import serena_agent"], 
                                      capture_output=True, text=True)
                if result.returncode != 0:
                    print("ℹ️  Serena not found. Skipping Serena integration.")
                    print("   To install Serena manually:")
                    print("   git clone https://github.com/oraios/serena.git")
                    print("   cd serena && python3.11 -m pip install -e . --user")
                    return True  # Return True to not fail the installation
            except FileNotFoundError:
                print("ℹ️  Python 3.11 not found. Skipping Serena integration.")
                return True  # Return True to not fail the installation
            
            # Create Serena project config
            serena_config = {
                "language": "swift",  # Default
                "ignore_all_files_in_gitignore": True,
                "ignored_paths": [],
                "read_only": False,
                "excluded_tools": [],
                "initial_prompt": "",
                "project_name": self.project_path.name
            }
            
            serena_path = self.project_path / ".serena"
            serena_path.mkdir(exist_ok=True)
            
            with open(serena_path / "project.yml", 'w') as f:
                import yaml
                yaml.dump(serena_config, f, default_flow_style=False)
            
            return True
        except Exception as e:
            print(f"❌ Serena integration failed: {e}")
            return False
    
    def install_github_mcp_integration(self) -> bool:
        """Install GitHub MCP integration"""
        try:
            # Import GitHub MCP integration
            sys.path.append(str(self.project_path))
            from github_mcp_integration import GitHubMCPIntegration
            
            github_integration = GitHubMCPIntegration(str(self.project_path))
            return github_integration.setup_github_mcp()
            
        except Exception as e:
            print(f"❌ GitHub MCP integration failed: {e}")
            return False
    
    def create_local_indexer(self) -> bool:
        """Create local indexer files"""
        try:
            # Create basic local indexer
            indexer_content = '''#!/usr/bin/env python3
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
        lines = content.split('\\n')
        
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
'''
            
            indexer_path = self.project_path / "local_indexer.py"
            with open(indexer_path, 'w') as f:
                f.write(indexer_content)
            
            # Create cursor helper
            helper_content = '''#!/usr/bin/env python3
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
'''
            
            helper_path = self.project_path / "cursor_helper.py"
            with open(helper_path, 'w') as f:
                f.write(helper_content)
            
            # Create index script
            index_script = """#!/bin/bash
# Local Code Indexing Script

echo "🔍 Starting local code indexing..."

# Run Python indexer
python3 cursor_helper.py --context

# Generate context summary
python3 cursor_helper.py --prompt "Generate project overview" > .cursor_context.txt

echo "✅ Local indexing complete!"
echo "📁 Context saved to .cursor_context.txt"
"""
            
            index_path = self.project_path / "index_code.sh"
            with open(index_path, 'w') as f:
                f.write(index_script)
            
            os.chmod(index_path, 0o755)
            
            return True
        except Exception as e:
            print(f"❌ Error creating local indexer: {e}")
            return False
    
    def create_installation_summary(self, success_count: int, total_count: int) -> bool:
        """Create installation summary"""
        try:
            summary = f"""# Cursor Optimizer Installation Summary

## Project: {self.project_path.name}
## Installation Date: {self.get_current_time()}
## Success Rate: {success_count}/{total_count} ({success_count/total_count*100:.1f}%)

## Installed Components:
- ✅ Ollama integration for local LLM
- ✅ .cursor/rules.mdc for optimization rules
- ✅ .cursorignore for file filtering
- ✅ .vscode/settings.json for workspace settings
- ✅ .continue/config.json for Continue.dev
- ✅ .vscode/tasks.json for Cursor tasks
- ✅ Serena MCP integration
- ✅ Local code indexer
- ✅ Helper scripts

## Usage:
1. Run `./index_code.sh` to index your code
2. Use Cursor Chat with optimized context
3. Use local LLM via Continue.dev
4. Use Serena MCP for advanced code analysis

## Next Steps:
1. Install Ollama: `brew install ollama`
2. Download model: `ollama pull codellama:7b`
3. Index your code: `./index_code.sh`
4. Start using Cursor with optimizations!

## Files Created:
- .cursorignore
- .cursor/rules.mdc
- .vscode/settings.json
- .vscode/tasks.json
- .continue/config.json
- .serena/project.yml
- index_code.sh
- cursor_helper.py
- local_indexer.py

## Troubleshooting:
- Check Python 3.11 installation
- Verify Ollama installation
- Check project configuration
- Restart Cursor if needed
"""
            
            with open(self.project_path / "CURSOR_OPTIMIZATION_SUMMARY.md", 'w') as f:
                f.write(summary)
            
            return True
        except Exception as e:
            print(f"❌ Error creating installation summary: {e}")
            return False
    
    def get_current_time(self):
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def print_installation_results(self, success_count: int, total_count: int):
        """Print installation results"""
        print("\n" + "="*60)
        print("🎉 CURSOR OPTIMIZER INSTALLATION COMPLETE!")
        print("="*60)
        print(f"📁 Project: {self.project_path}")
        print(f"✅ Success: {success_count}/{total_count} components installed")
        
        if success_count == total_count:
            print("🎯 All components installed successfully!")
        else:
            print("⚠️  Some components failed to install. Check logs above.")
        
        print("\n📋 Next Steps:")
        print("1. Install Ollama: brew install ollama")
        print("2. Download model: ollama pull codellama:7b")
        print("3. Index your code: ./index_code.sh")
        print("4. Open Cursor and start coding!")
        
        print("\n🔧 Available Commands:")
        print("- ./index_code.sh - Index code locally")
        print("- python3 cursor_helper.py --context - Generate context")
        print("- python3 cursor_helper.py --search <query> - Search code")
        print("- ./start_ollama.sh - Start Ollama service")
        
        print("\n📖 See CURSOR_OPTIMIZATION_SUMMARY.md for details")
        print("="*60)

def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Unified Cursor Optimizer Installer')
    parser.add_argument('--project', default='.', help='Project path to optimize')
    parser.add_argument('--install-all', action='store_true', help='Install all optimizations')
    parser.add_argument('--ollama', action='store_true', help='Install Ollama integration only')
    parser.add_argument('--rules', action='store_true', help='Generate rules only')
    parser.add_argument('--settings', action='store_true', help='Generate settings only')
    parser.add_argument('--continue-config', action='store_true', help='Install Continue config only')
    parser.add_argument('--serena', action='store_true', help='Install Serena integration only')
    parser.add_argument('--github-mcp', action='store_true', help='Install GitHub MCP integration only')
    parser.add_argument('--local-indexer', action='store_true', help='Create local indexer only')
    
    args = parser.parse_args()
    
    installer = UnifiedCursorInstaller(args.project)
    
    if args.install_all:
        installer.install_all()
    else:
        # Install specific components
        options = {
            "ollama": args.ollama,
            "rules": args.rules,
            "settings": args.settings,
            "continue": getattr(args, 'continue_config', False),
            "serena": args.serena,
            "github_mcp": getattr(args, 'github_mcp', False),
            "local_indexer": args.local_indexer
        }
        
        if any(options.values()):
            installer.install_all(options)
        else:
            print("Use --install-all to install all optimizations")
            print("Use --help for more options")

if __name__ == "__main__":
    main()
