#!/usr/bin/env python3
"""
Ollama Integration Module
Handles local LLM integration with Ollama for Cursor optimization
"""

import json
import subprocess
import platform
from pathlib import Path
from typing import Dict, List, Any, Optional

class OllamaIntegration:
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).resolve()
        self.system = platform.system().lower()
        self.is_macos = self.system == "darwin"
        self.is_linux = self.system == "linux"
        self.is_windows = self.system == "windows"
        
    def check_installation(self) -> bool:
        """Check if Ollama is installed"""
        try:
            result = subprocess.run(["ollama", "--version"], 
                                  capture_output=True, text=True)
            return result.returncode == 0
        except FileNotFoundError:
            return False
    
    def install_ollama(self) -> bool:
        """Install Ollama based on OS"""
        print("📦 Installing Ollama...")
        
        try:
            if self.is_macos:
                subprocess.run(["brew", "install", "ollama"], check=True)
            elif self.is_linux:
                subprocess.run(["curl", "-fsSL", "https://ollama.ai/install.sh"], 
                             shell=True, check=True)
            else:
                print("⚠️  Please install Ollama manually from https://ollama.ai")
                return False
            
            print("✅ Ollama installed successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install Ollama: {e}")
            return False
    
    def download_models(self, models: List[str] = None) -> bool:
        """Download recommended models"""
        if models is None:
            models = ["codellama:7b", "codellama:13b", "llama2:7b"]
        
        print("📥 Downloading Ollama models...")
        
        for model in models:
            try:
                print(f"📥 Downloading {model}...")
                result = subprocess.run(["ollama", "pull", model], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    print(f"✅ {model} downloaded successfully")
                else:
                    print(f"⚠️  Failed to download {model}: {result.stderr}")
            except Exception as e:
                print(f"❌ Error downloading {model}: {e}")
                return False
        
        return True
    
    def create_continue_config(self) -> bool:
        """Create Continue.dev configuration for Ollama"""
        print("🔧 Creating Continue.dev config...")
        
        config = {
            "models": [
                {
                    "title": "Local CodeLlama 7B",
                    "provider": "ollama",
                    "model": "codellama:7b",
                    "context_length": 16384,
                    "template": "code"
                },
                {
                    "title": "Local CodeLlama 13B", 
                    "provider": "ollama",
                    "model": "codellama:13b",
                    "context_length": 16384,
                    "template": "code"
                },
                {
                    "title": "Local Llama2 7B",
                    "provider": "ollama", 
                    "model": "llama2:7b",
                    "context_length": 4096,
                    "template": "llama2"
                }
            ],
            "contextProviders": [
                {
                    "name": "codebase",
                    "params": {
                        "indexingProgressCallback": "progress"
                    }
                },
                {
                    "name": "files",
                    "params": {
                        "maxDepth": 5
                    }
                }
            ],
            "customCommands": [
                {
                    "name": "analyze_code",
                    "description": "Analyze code using local LLM",
                    "prompt": "Please analyze the following code and provide insights, suggestions, and potential improvements."
                },
                {
                    "name": "explain_code",
                    "description": "Explain code functionality",
                    "prompt": "Please explain what this code does, how it works, and its purpose in the project."
                },
                {
                    "name": "refactor_code",
                    "description": "Suggest code refactoring",
                    "prompt": "Please suggest ways to refactor this code to make it more maintainable, readable, and efficient."
                }
            ],
            "tabAutocompleteModel": {
                "title": "Local CodeLlama 7B",
                "provider": "ollama",
                "model": "codellama:7b"
            }
        }
        
        continue_path = self.project_path / ".continue"
        continue_path.mkdir(exist_ok=True)
        
        with open(continue_path / "config.json", 'w') as f:
            json.dump(config, f, indent=2)
        
        print("✅ Continue.dev config created")
        return True
    
    def create_cursor_config(self) -> bool:
        """Create Cursor configuration for Ollama"""
        print("🔧 Creating Cursor config...")
        
        cursor_config = {
            "cursor.general.enableLocalLLM": True,
            "cursor.chat.enableLocalLLM": True,
            "cursor.chat.localLLMProvider": "ollama",
            "cursor.chat.localLLMModel": "codellama:7b",
            "cursor.chat.enableContextCompression": True,
            "cursor.chat.maxContextLength": 16384,
            "cursor.composer.enableLocalLLM": True,
            "cursor.composer.localLLMProvider": "ollama",
            "cursor.composer.localLLMModel": "codellama:7b"
        }
        
        # Try to update existing Cursor settings
        cursor_config_path = Path.home() / "Library" / "Application Support" / "Cursor" / "User" / "settings.json"
        if cursor_config_path.exists():
            try:
                with open(cursor_config_path, 'r') as f:
                    existing_settings = json.load(f)
                
                existing_settings.update(cursor_config)
                
                with open(cursor_config_path, 'w') as f:
                    json.dump(existing_settings, f, indent=2)
                
                print("✅ Cursor config updated")
                return True
            except Exception as e:
                print(f"⚠️  Could not update Cursor settings: {e}")
                return False
        else:
            print("⚠️  Cursor settings not found. Please configure manually.")
            return False
    
    def create_ollama_scripts(self) -> bool:
        """Create helper scripts for Ollama"""
        print("🔧 Creating Ollama helper scripts...")
        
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
        
        # Stop Ollama script
        stop_script = """#!/bin/bash
# Stop Ollama service

echo "🛑 Stopping Ollama service..."

if pgrep -x "ollama" > /dev/null; then
    pkill -x "ollama"
    echo "✅ Ollama stopped"
else
    echo "ℹ️  Ollama is not running"
fi
"""
        
        stop_path = self.project_path / "stop_ollama.sh"
        with open(stop_path, 'w') as f:
            f.write(stop_script)
        
        os.chmod(stop_path, 0o755)
        
        print("✅ Ollama helper scripts created")
        return True
    
    def test_ollama_connection(self) -> bool:
        """Test Ollama connection"""
        print("🧪 Testing Ollama connection...")
        
        try:
            result = subprocess.run(["ollama", "list"], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print("✅ Ollama connection successful")
                print(f"📋 Available models:\n{result.stdout}")
                return True
            else:
                print(f"❌ Ollama connection failed: {result.stderr}")
                return False
        except Exception as e:
            print(f"❌ Error testing Ollama: {e}")
            return False
    
    def setup_complete_ollama_integration(self) -> bool:
        """Setup complete Ollama integration"""
        print("🚀 Setting up complete Ollama integration...")
        
        # 1. Check/Install Ollama
        if not self.check_installation():
            if not self.install_ollama():
                return False
        
        # 2. Download models
        if not self.download_models():
            return False
        
        # 3. Create Continue config
        if not self.create_continue_config():
            return False
        
        # 4. Create Cursor config
        if not self.create_cursor_config():
            return False
        
        # 5. Create helper scripts
        if not self.create_ollama_scripts():
            return False
        
        # 6. Test connection
        if not self.test_ollama_connection():
            return False
        
        print("✅ Complete Ollama integration setup successful!")
        return True
    
    def get_usage_instructions(self) -> str:
        """Get usage instructions"""
        return """
# Ollama Integration Usage

## Starting Ollama
```bash
./start_ollama.sh
```

## Stopping Ollama
```bash
./stop_ollama.sh
```

## Available Models
- codellama:7b - Best for code completion and analysis
- codellama:13b - More powerful but slower
- llama2:7b - General purpose

## Using in Cursor
1. Open Cursor
2. Use Continue.dev extension
3. Select "Local CodeLlama 7B" model
4. Start coding with local LLM!

## Using in Continue.dev
1. Install Continue.dev extension
2. Open Continue panel
3. Select local model
4. Use custom commands for code analysis

## Benefits
- No API costs
- Complete privacy
- Offline usage
- Fast local processing
"""

def main():
    """Main function for CLI usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Ollama Integration Setup')
    parser.add_argument('--project', default='.', help='Project path')
    parser.add_argument('--setup', action='store_true', help='Setup complete integration')
    parser.add_argument('--test', action='store_true', help='Test Ollama connection')
    parser.add_argument('--download-models', action='store_true', help='Download models')
    
    args = parser.parse_args()
    
    ollama = OllamaIntegration(args.project)
    
    if args.setup:
        ollama.setup_complete_ollama_integration()
    elif args.test:
        ollama.test_ollama_connection()
    elif args.download_models:
        ollama.download_models()
    else:
        print("Use --help for available options")

if __name__ == "__main__":
    main()
