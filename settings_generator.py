#!/usr/bin/env python3
"""
Settings Generator Module
Generates various settings files for Cursor optimization
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional

class SettingsGenerator:
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).resolve()
        
    def detect_project_type(self) -> str:
        """Detect project type based on files"""
        if (self.project_path / "package.json").exists():
            return "nodejs"
        elif (self.project_path / "requirements.txt").exists() or (self.project_path / "pyproject.toml").exists():
            return "python"
        elif (self.project_path / "Cargo.toml").exists():
            return "rust"
        elif (self.project_path / "go.mod").exists():
            return "go"
        elif (self.project_path / "pom.xml").exists():
            return "java"
        elif (self.project_path / "Podfile").exists() or (self.project_path / "*.xcodeproj").exists():
            return "ios"
        elif (self.project_path / "build.gradle").exists():
            return "android"
        elif (self.project_path / "*.csproj").exists():
            return "csharp"
        elif (self.project_path / "composer.json").exists():
            return "php"
        else:
            return "general"
    
    def generate_cursorignore(self, project_type: str = None) -> str:
        """Generate .cursorignore content"""
        if project_type is None:
            project_type = self.detect_project_type()
        
        base_ignore = """# Cursor ignore file
# Exclude files that don't need AI analysis

# Build artifacts
build/
DerivedData/
*.xcworkspace/xcuserdata/
*.xcodeproj/xcuserdata/
dist/
target/
out/

# Dependencies
Pods/
Carthage/
SwiftPM/
node_modules/
vendor/
target/

# Generated files
*.generated.swift
*.pb.swift
*.pb.go
*.pb.py
*.generated.js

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
        
        type_specific_ignore = self.get_type_specific_ignore(project_type)
        return base_ignore + "\n" + type_specific_ignore
    
    def get_type_specific_ignore(self, project_type: str) -> str:
        """Get type-specific ignore patterns"""
        ignore_map = {
            "nodejs": """
# Node.js specific
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.npm
.yarn-integrity
.next/
.nuxt/
dist/
build/
coverage/
.nyc_output/
""",
            "python": """
# Python specific
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
env.bak/
venv.bak/
.pytest_cache/
.coverage
htmlcov/
""",
            "rust": """
# Rust specific
target/
Cargo.lock
*.pdb
""",
            "go": """
# Go specific
vendor/
*.exe
*.exe~
*.dll
*.so
*.dylib
""",
            "java": """
# Java specific
target/
*.class
*.jar
*.war
*.ear
*.zip
*.tar.gz
*.rar
""",
            "ios": """
# iOS specific
DerivedData/
*.xcworkspace/xcuserdata/
*.xcodeproj/xcuserdata/
Pods/
Carthage/
*.ipa
*.dSYM/
""",
            "android": """
# Android specific
build/
.gradle/
local.properties
*.apk
*.aab
""",
            "csharp": """
# C# specific
bin/
obj/
*.user
*.suo
*.cache
""",
            "php": """
# PHP specific
vendor/
composer.lock
""",
            "general": ""
        }
        
        return ignore_map.get(project_type, "")
    
    def generate_vscode_settings(self, project_type: str = None) -> Dict[str, Any]:
        """Generate .vscode/settings.json"""
        if project_type is None:
            project_type = self.detect_project_type()
        
        base_settings = {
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
            },
            "files.watcherExclude": {
                "**/build/**": True,
                "**/DerivedData/**": True,
                "**/Pods/**": True,
                "**/node_modules/**": True,
                "**/target/**": True,
                "**/vendor/**": True
            }
        }
        
        type_specific_settings = self.get_type_specific_vscode_settings(project_type)
        base_settings.update(type_specific_settings)
        
        return base_settings
    
    def get_type_specific_vscode_settings(self, project_type: str) -> Dict[str, Any]:
        """Get type-specific VSCode settings"""
        settings_map = {
            "nodejs": {
                "typescript.preferences.importModuleSpecifier": "relative",
                "javascript.preferences.importModuleSpecifier": "relative",
                "eslint.workingDirectories": ["."],
                "prettier.requireConfig": True
            },
            "python": {
                "python.defaultInterpreterPath": "python3",
                "python.linting.enabled": True,
                "python.linting.pylintEnabled": True,
                "python.formatting.provider": "black"
            },
            "rust": {
                "rust-analyzer.cargo.features": "all",
                "rust-analyzer.checkOnSave": True
            },
            "go": {
                "go.useLanguageServer": True,
                "go.formatTool": "goimports"
            },
            "java": {
                "java.configuration.updateBuildConfiguration": "automatic",
                "java.compile.nullAnalysis.mode": "automatic"
            },
            "ios": {
                "swift.path": "/usr/bin/swift",
                "swift.buildPath": "build",
                "swift.target": "x86_64-apple-macosx10.10"
            },
            "android": {
                "java.configuration.updateBuildConfiguration": "automatic"
            },
            "csharp": {
                "omnisharp.enableRoslynAnalyzers": True,
                "omnisharp.enableEditorConfigSupport": True
            },
            "php": {
                "php.validate.executablePath": "php",
                "php.suggest.basic": False
            },
            "general": {}
        }
        
        return settings_map.get(project_type, {})
    
    def generate_cursor_settings(self, project_type: str = None) -> Dict[str, Any]:
        """Generate Cursor-specific settings"""
        if project_type is None:
            project_type = self.detect_project_type()
        
        cursor_settings = {
            "mcp.servers": {
                "serena": {
                    "command": "python3.11",
                    "args": ["-m", "serena_agent.mcp_server"],
                    "env": {
                        "SERENA_PROJECT_PATH": str(self.project_path)
                    }
                }
            },
            "cursor.general.enableCodebaseIndexing": True,
            "cursor.chat.enableContextCompression": True,
            "cursor.chat.maxFileReferences": 10,
            "cursor.chat.enableLocalLLM": True,
            "cursor.composer.enableLocalLLM": True
        }
        
        return cursor_settings
    
    def generate_tasks(self, project_type: str = None) -> Dict[str, Any]:
        """Generate .vscode/tasks.json"""
        if project_type is None:
            project_type = self.detect_project_type()
        
        base_tasks = {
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
        
        type_specific_tasks = self.get_type_specific_tasks(project_type)
        base_tasks["tasks"].extend(type_specific_tasks)
        
        return base_tasks
    
    def get_type_specific_tasks(self, project_type: str) -> List[Dict[str, Any]]:
        """Get type-specific tasks"""
        tasks_map = {
            "nodejs": [
                {
                    "label": "Install Dependencies",
                    "type": "shell",
                    "command": "npm",
                    "args": ["install"],
                    "group": "build"
                },
                {
                    "label": "Run Tests",
                    "type": "shell",
                    "command": "npm",
                    "args": ["test"],
                    "group": "test"
                }
            ],
            "python": [
                {
                    "label": "Install Dependencies",
                    "type": "shell",
                    "command": "pip3",
                    "args": ["install", "-r", "requirements.txt"],
                    "group": "build"
                },
                {
                    "label": "Run Tests",
                    "type": "shell",
                    "command": "python3",
                    "args": ["-m", "pytest"],
                    "group": "test"
                }
            ],
            "rust": [
                {
                    "label": "Build",
                    "type": "shell",
                    "command": "cargo",
                    "args": ["build"],
                    "group": "build"
                },
                {
                    "label": "Run Tests",
                    "type": "shell",
                    "command": "cargo",
                    "args": ["test"],
                    "group": "test"
                }
            ],
            "go": [
                {
                    "label": "Build",
                    "type": "shell",
                    "command": "go",
                    "args": ["build"],
                    "group": "build"
                },
                {
                    "label": "Run Tests",
                    "type": "shell",
                    "command": "go",
                    "args": ["test", "./..."],
                    "group": "test"
                }
            ],
            "ios": [
                {
                    "label": "Build iOS",
                    "type": "shell",
                    "command": "xcodebuild",
                    "args": ["-workspace", "*.xcworkspace", "-scheme", "YourScheme", "build"],
                    "group": "build"
                }
            ],
            "general": []
        }
        
        return tasks_map.get(project_type, [])
    
    def save_cursorignore(self, content: str) -> bool:
        """Save .cursorignore file"""
        try:
            ignore_path = self.project_path / ".cursorignore"
            with open(ignore_path, 'w') as f:
                f.write(content)
            print("✅ .cursorignore created")
            return True
        except Exception as e:
            print(f"❌ Failed to save .cursorignore: {e}")
            return False
    
    def save_vscode_settings(self, settings: Dict[str, Any]) -> bool:
        """Save .vscode/settings.json"""
        try:
            vscode_path = self.project_path / ".vscode"
            vscode_path.mkdir(exist_ok=True)
            
            settings_path = vscode_path / "settings.json"
            with open(settings_path, 'w') as f:
                json.dump(settings, f, indent=2)
            print("✅ .vscode/settings.json created")
            return True
        except Exception as e:
            print(f"❌ Failed to save .vscode/settings.json: {e}")
            return False
    
    def save_tasks(self, tasks: Dict[str, Any]) -> bool:
        """Save .vscode/tasks.json"""
        try:
            vscode_path = self.project_path / ".vscode"
            vscode_path.mkdir(exist_ok=True)
            
            tasks_path = vscode_path / "tasks.json"
            with open(tasks_path, 'w') as f:
                json.dump(tasks, f, indent=2)
            print("✅ .vscode/tasks.json created")
            return True
        except Exception as e:
            print(f"❌ Failed to save .vscode/tasks.json: {e}")
            return False
    
    def generate_all_settings(self, project_type: str = None) -> bool:
        """Generate all settings files"""
        if project_type is None:
            project_type = self.detect_project_type()
        
        print(f"🔧 Generating settings for project type: {project_type}")
        
        # Generate .cursorignore
        cursorignore_content = self.generate_cursorignore(project_type)
        if not self.save_cursorignore(cursorignore_content):
            return False
        
        # Generate .vscode/settings.json
        vscode_settings = self.generate_vscode_settings(project_type)
        if not self.save_vscode_settings(vscode_settings):
            return False
        
        # Generate .vscode/tasks.json
        tasks = self.generate_tasks(project_type)
        if not self.save_tasks(tasks):
            return False
        
        print("✅ All settings files generated successfully")
        return True

def main():
    """Main function for CLI usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Settings Generator')
    parser.add_argument('--project', default='.', help='Project path')
    parser.add_argument('--type', help='Project type (nodejs, python, rust, go, java, ios, android, csharp, php)')
    parser.add_argument('--generate', action='store_true', help='Generate all settings')
    
    args = parser.parse_args()
    
    generator = SettingsGenerator(args.project)
    
    if args.generate:
        generator.generate_all_settings(args.type)
    else:
        print("Use --generate to generate all settings")
        print("Use --help for more options")

if __name__ == "__main__":
    main()
