#!/usr/bin/env python3
"""
Serena Integration Module
Handles Serena MCP integration for Cursor optimization
"""

import json
import subprocess
import yaml
from pathlib import Path
from typing import Dict, List, Any, Optional

class SerenaIntegration:
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).resolve()
        
    def check_serena_installed(self) -> bool:
        """Check if Serena is installed"""
        try:
            result = subprocess.run(["python3.11", "-c", "import serena_agent"], 
                                  capture_output=True, text=True)
            return result.returncode == 0
        except FileNotFoundError:
            return False
    
    def install_serena(self) -> bool:
        """Install Serena MCP server"""
        print("📦 Installing Serena MCP server...")
        
        try:
            # Clone Serena repository
            serena_path = self.project_path / "serena"
            if not serena_path.exists():
                subprocess.run([
                    "git", "clone", 
                    "https://github.com/oraios/serena.git",
                    str(serena_path)
                ], check=True)
            
            # Install Serena
            subprocess.run([
                "python3.11", "-m", "pip", "install", "-e", ".", "--user"
            ], cwd=serena_path, check=True)
            
            print("✅ Serena installed successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install Serena: {e}")
            return False
    
    def detect_project_language(self) -> str:
        """Detect project language"""
        if (self.project_path / "*.swift").exists():
            return "swift"
        elif (self.project_path / "*.py").exists():
            return "python"
        elif (self.project_path / "*.js").exists() or (self.project_path / "*.ts").exists():
            return "typescript"
        elif (self.project_path / "*.rs").exists():
            return "rust"
        elif (self.project_path / "*.go").exists():
            return "go"
        elif (self.project_path / "*.java").exists():
            return "java"
        elif (self.project_path / "*.cs").exists():
            return "csharp"
        elif (self.project_path / "*.php").exists():
            return "php"
        else:
            return "swift"  # Default
    
    def generate_serena_config(self, language: str = None) -> Dict[str, Any]:
        """Generate Serena project configuration"""
        if language is None:
            language = self.detect_project_language()
        
        config = {
            "language": language,
            "ignore_all_files_in_gitignore": True,
            "ignored_paths": [
                "**/node_modules/**",
                "**/build/**",
                "**/dist/**",
                "**/target/**",
                "**/Pods/**",
                "**/DerivedData/**",
                "**/.git/**",
                "**/vendor/**"
            ],
            "read_only": False,
            "excluded_tools": [],
            "initial_prompt": f"# {self.project_path.name} Project\n\nThis is a {language} project. Please help with code analysis, refactoring, and development tasks.",
            "project_name": self.project_path.name
        }
        
        return config
    
    def save_serena_config(self, config: Dict[str, Any]) -> bool:
        """Save Serena configuration"""
        try:
            serena_path = self.project_path / ".serena"
            serena_path.mkdir(exist_ok=True)
            
            config_path = serena_path / "project.yml"
            with open(config_path, 'w') as f:
                yaml.dump(config, f, default_flow_style=False)
            
            print("✅ Serena config created")
            return True
        except Exception as e:
            print(f"❌ Failed to save Serena config: {e}")
            return False
    
    def create_cursor_mcp_config(self) -> bool:
        """Create Cursor MCP configuration for Serena"""
        print("🔧 Creating Cursor MCP config...")
        
        mcp_config = {
            "mcp.servers": {
                "serena": {
                    "command": "python3.11",
                    "args": [
                        "-m",
                        "serena_agent.mcp_server"
                    ],
                    "env": {
                        "SERENA_PROJECT_PATH": str(self.project_path)
                    }
                }
            }
        }
        
        # Try to update existing Cursor settings
        cursor_config_path = Path.home() / "Library" / "Application Support" / "Cursor" / "User" / "settings.json"
        if cursor_config_path.exists():
            try:
                with open(cursor_config_path, 'r') as f:
                    existing_settings = json.load(f)
                
                existing_settings.update(mcp_config)
                
                with open(cursor_config_path, 'w') as f:
                    json.dump(existing_settings, f, indent=2)
                
                print("✅ Cursor MCP config updated")
                return True
            except Exception as e:
                print(f"⚠️  Could not update Cursor settings: {e}")
                return False
        else:
            print("⚠️  Cursor settings not found. Please configure manually.")
            return False
    
    def create_serena_scripts(self) -> bool:
        """Create helper scripts for Serena"""
        print("🔧 Creating Serena helper scripts...")
        
        # Index project script
        index_script = """#!/bin/bash
# Index project with Serena

echo "🔍 Indexing project with Serena..."

# Check if Serena is available
if ! python3.11 -c "import serena_agent" 2>/dev/null; then
    echo "❌ Serena not found. Please install it first."
    exit 1
fi

# Index project
python3.11 -m serena_agent.mcp_server --project .

echo "✅ Project indexed with Serena"
"""
        
        index_path = self.project_path / "index_serena.sh"
        with open(index_path, 'w') as f:
            f.write(index_script)
        
        os.chmod(index_path, 0o755)
        
        # Serena tools script
        tools_script = """#!/bin/bash
# List available Serena tools

echo "🔧 Available Serena tools:"
echo ""

python3.11 -c "
import serena_agent
from serena_agent.mcp_server import list_tools

tools = list_tools()
for tool in tools:
    print(f'  {tool.name}: {tool.description}')
"
"""
        
        tools_path = self.project_path / "serena_tools.sh"
        with open(tools_path, 'w') as f:
            f.write(tools_script)
        
        os.chmod(tools_path, 0o755)
        
        # Serena health check script
        health_script = """#!/bin/bash
# Check Serena health

echo "🏥 Checking Serena health..."

# Check if Serena is installed
if ! python3.11 -c "import serena_agent" 2>/dev/null; then
    echo "❌ Serena not installed"
    exit 1
fi

# Check if project is indexed
if [ ! -f ".serena/project.yml" ]; then
    echo "⚠️  Project not configured for Serena"
    exit 1
fi

# Check if MCP server can start
if python3.11 -m serena_agent.mcp_server --help >/dev/null 2>&1; then
    echo "✅ Serena is healthy"
else
    echo "❌ Serena MCP server not working"
    exit 1
fi
"""
        
        health_path = self.project_path / "serena_health.sh"
        with open(health_path, 'w') as f:
            f.write(health_script)
        
        os.chmod(health_path, 0o755)
        
        print("✅ Serena helper scripts created")
        return True
    
    def create_serena_workflow(self) -> bool:
        """Create Serena workflow documentation"""
        print("🔧 Creating Serena workflow documentation...")
        
        workflow_content = f"""# Serena MCP Workflow for {self.project_path.name}

## Overview
Serena MCP provides advanced code analysis and editing capabilities through Cursor.

## Setup
1. Ensure Serena is installed: `./serena_health.sh`
2. Index project: `./index_serena.sh`
3. Open Cursor and start using Serena tools

## Available Tools

### Code Analysis
- `find_symbol`: Search for symbols in code
- `get_symbols_overview`: Get overview of file symbols
- `find_referencing_symbols`: Find references to symbols

### Code Editing
- `replace_symbol_body`: Replace symbol definition
- `insert_after_symbol`: Insert content after symbol
- `insert_before_symbol`: Insert content before symbol

### File Operations
- `read_file`: Read file contents
- `create_text_file`: Create new file
- `list_dir`: List directory contents

### Search
- `search_for_pattern`: Search for patterns
- `find_file`: Find files by name

### Memory
- `write_memory`: Save information for later
- `read_memory`: Retrieve saved information
- `list_memories`: List all memories

## Usage Examples

### In Cursor Chat:
```
"Use Serena to find all classes in the project"
"Use Serena to analyze the UserService class"
"Use Serena to find all references to LoginViewController"
```

### Direct Tool Usage:
```bash
# List available tools
./serena_tools.sh

# Index project
./index_serena.sh

# Health check
./serena_health.sh
```

## Best Practices

1. **Index regularly**: Run `./index_serena.sh` after major changes
2. **Use focused queries**: Be specific about what you want to analyze
3. **Leverage memory**: Save important findings with `write_memory`
4. **Combine tools**: Use multiple tools together for complex tasks

## Troubleshooting

### Serena not working:
1. Check installation: `python3.11 -c "import serena_agent"`
2. Check project config: `cat .serena/project.yml`
3. Reindex project: `./index_serena.sh`

### MCP connection issues:
1. Check Cursor settings for MCP config
2. Restart Cursor
3. Check Python 3.11 installation

### Performance issues:
1. Exclude unnecessary files in `.serena/project.yml`
2. Use focused queries instead of broad analysis
3. Clear cache if needed

## Advanced Usage

### Custom Contexts
Create custom contexts in `.serena/contexts/` for specific workflows.

### Custom Modes
Create custom modes in `.serena/modes/` for different development phases.

### Integration with Other Tools
Serena works well with:
- Continue.dev for local LLM
- Ollama for local models
- Cursor's built-in features
"""
        
        workflow_path = self.project_path / "SERENA_WORKFLOW.md"
        with open(workflow_path, 'w') as f:
            f.write(workflow_content)
        
        print("✅ Serena workflow documentation created")
        return True
    
    def setup_complete_serena_integration(self, language: str = None) -> bool:
        """Setup complete Serena integration"""
        print("🚀 Setting up complete Serena integration...")
        
        # 1. Check if Serena is already installed
        if not self.check_serena_installed():
            print("ℹ️  Serena not found. Skipping Serena integration.")
            print("   To install Serena manually:")
            print("   git clone https://github.com/oraios/serena.git")
            print("   cd serena && python3.11 -m pip install -e . --user")
            return True  # Return True to not fail the installation
        
        # 2. Generate config
        config = self.generate_serena_config(language)
        if not self.save_serena_config(config):
            return False
        
        # 3. Create Cursor MCP config
        if not self.create_cursor_mcp_config():
            return False
        
        # 4. Create helper scripts
        if not self.create_serena_scripts():
            return False
        
        # 5. Create workflow documentation
        if not self.create_serena_workflow():
            return False
        
        print("✅ Complete Serena integration setup successful!")
        return True
    
    def get_usage_instructions(self) -> str:
        """Get usage instructions"""
        return """
# Serena Integration Usage

## Quick Start
1. Run health check: `./serena_health.sh`
2. Index project: `./index_serena.sh`
3. Open Cursor and start using Serena tools

## Available Scripts
- `./serena_health.sh` - Check Serena health
- `./index_serena.sh` - Index project
- `./serena_tools.sh` - List available tools

## Using in Cursor
1. Open Cursor
2. Use chat with Serena tools
3. Example: "Use Serena to find all classes in the project"

## Benefits
- Advanced code analysis
- Symbol-based navigation
- Memory for context
- Integration with Cursor
- No API costs (local processing)

## Troubleshooting
- Check Python 3.11 installation
- Verify Serena installation
- Check project configuration
- Restart Cursor if needed
"""

def main():
    """Main function for CLI usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Serena Integration Setup')
    parser.add_argument('--project', default='.', help='Project path')
    parser.add_argument('--language', help='Project language (swift, python, typescript, rust, go, java, csharp, php)')
    parser.add_argument('--setup', action='store_true', help='Setup complete integration')
    parser.add_argument('--check', action='store_true', help='Check Serena installation')
    parser.add_argument('--install', action='store_true', help='Install Serena')
    
    args = parser.parse_args()
    
    serena = SerenaIntegration(args.project)
    
    if args.setup:
        serena.setup_complete_serena_integration(args.language)
    elif args.check:
        if serena.check_serena_installed():
            print("✅ Serena is installed")
        else:
            print("❌ Serena is not installed")
    elif args.install:
        serena.install_serena()
    else:
        print("Use --help for available options")

if __name__ == "__main__":
    main()
