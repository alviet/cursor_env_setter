#!/usr/bin/env python3
"""
Continue Config Module
Generates Continue.dev configuration for local LLM integration
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional

class ContinueConfigGenerator:
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).resolve()
        
    def generate_continue_config(self, models: List[str] = None) -> Dict[str, Any]:
        """Generate Continue.dev configuration"""
        if models is None:
            models = ["codellama:7b", "codellama:13b", "llama2:7b"]
        
        config = {
            "models": self.generate_models_config(models),
            "contextProviders": self.generate_context_providers(),
            "customCommands": self.generate_custom_commands(),
            "tabAutocompleteModel": self.generate_tab_autocomplete_config(models[0]),
            "allowAnonymousTelemetry": False,
            "embeddingsProvider": {
                "provider": "ollama",
                "model": "nomic-embed-text"
            }
        }
        
        return config
    
    def generate_models_config(self, models: List[str]) -> List[Dict[str, Any]]:
        """Generate models configuration"""
        models_config = []
        
        for model in models:
            if "codellama" in model:
                models_config.append({
                    "title": f"Local {model.title()}",
                    "provider": "ollama",
                    "model": model,
                    "context_length": 16384,
                    "template": "code",
                    "temperature": 0.1,
                    "top_p": 0.9,
                    "top_k": 40
                })
            elif "llama2" in model:
                models_config.append({
                    "title": f"Local {model.title()}",
                    "provider": "ollama",
                    "model": model,
                    "context_length": 4096,
                    "template": "llama2",
                    "temperature": 0.1,
                    "top_p": 0.9,
                    "top_k": 40
                })
            else:
                models_config.append({
                    "title": f"Local {model.title()}",
                    "provider": "ollama",
                    "model": model,
                    "context_length": 4096,
                    "temperature": 0.1,
                    "top_p": 0.9,
                    "top_k": 40
                })
        
        return models_config
    
    def generate_context_providers(self) -> List[Dict[str, Any]]:
        """Generate context providers configuration"""
        return [
            {
                "name": "codebase",
                "params": {
                    "indexingProgressCallback": "progress",
                    "maxDepth": 5,
                    "ignorePatterns": [
                        "**/node_modules/**",
                        "**/build/**",
                        "**/dist/**",
                        "**/target/**",
                        "**/Pods/**",
                        "**/DerivedData/**"
                    ]
                }
            },
            {
                "name": "files",
                "params": {
                    "maxDepth": 5,
                    "ignorePatterns": [
                        "**/node_modules/**",
                        "**/build/**",
                        "**/dist/**",
                        "**/target/**",
                        "**/Pods/**",
                        "**/DerivedData/**"
                    ]
                }
            },
            {
                "name": "diff",
                "params": {
                    "maxDepth": 5
                }
            },
            {
                "name": "open",
                "params": {
                    "maxDepth": 5
                }
            }
        ]
    
    def generate_custom_commands(self) -> List[Dict[str, Any]]:
        """Generate custom commands"""
        return [
            {
                "name": "analyze_code",
                "description": "Analyze code using local LLM",
                "prompt": "Please analyze the following code and provide insights, suggestions, and potential improvements. Focus on code quality, performance, and best practices."
            },
            {
                "name": "explain_code",
                "description": "Explain code functionality",
                "prompt": "Please explain what this code does, how it works, and its purpose in the project. Break it down into simple terms."
            },
            {
                "name": "refactor_code",
                "description": "Suggest code refactoring",
                "prompt": "Please suggest ways to refactor this code to make it more maintainable, readable, and efficient. Provide specific examples."
            },
            {
                "name": "debug_code",
                "description": "Help debug code issues",
                "prompt": "Please help debug this code. Identify potential issues, bugs, or problems and suggest solutions."
            },
            {
                "name": "optimize_code",
                "description": "Optimize code performance",
                "prompt": "Please analyze this code for performance issues and suggest optimizations. Focus on efficiency and resource usage."
            },
            {
                "name": "document_code",
                "description": "Generate code documentation",
                "prompt": "Please generate comprehensive documentation for this code, including function descriptions, parameters, return values, and usage examples."
            },
            {
                "name": "test_code",
                "description": "Generate test cases",
                "prompt": "Please generate comprehensive test cases for this code, including unit tests, edge cases, and integration tests."
            },
            {
                "name": "review_code",
                "description": "Code review and suggestions",
                "prompt": "Please perform a code review of this code. Check for best practices, potential issues, and suggest improvements."
            }
        ]
    
    def generate_tab_autocomplete_config(self, model: str) -> Dict[str, Any]:
        """Generate tab autocomplete configuration"""
        return {
            "title": f"Local {model.title()}",
            "provider": "ollama",
            "model": model,
            "temperature": 0.1,
            "top_p": 0.9,
            "top_k": 40
        }
    
    def generate_project_specific_config(self, project_type: str) -> Dict[str, Any]:
        """Generate project-specific configuration"""
        type_configs = {
            "nodejs": {
                "customCommands": [
                    {
                        "name": "npm_audit",
                        "description": "Run npm audit for security issues",
                        "prompt": "Please run npm audit and analyze the security vulnerabilities found. Suggest fixes and updates."
                    },
                    {
                        "name": "package_analysis",
                        "description": "Analyze package.json dependencies",
                        "prompt": "Please analyze the package.json file and suggest dependency updates, security fixes, and optimizations."
                    }
                ]
            },
            "python": {
                "customCommands": [
                    {
                        "name": "pip_audit",
                        "description": "Run pip audit for security issues",
                        "prompt": "Please run pip audit and analyze the security vulnerabilities found. Suggest fixes and updates."
                    },
                    {
                        "name": "requirements_analysis",
                        "description": "Analyze requirements.txt dependencies",
                        "prompt": "Please analyze the requirements.txt file and suggest dependency updates, security fixes, and optimizations."
                    }
                ]
            },
            "rust": {
                "customCommands": [
                    {
                        "name": "cargo_audit",
                        "description": "Run cargo audit for security issues",
                        "prompt": "Please run cargo audit and analyze the security vulnerabilities found. Suggest fixes and updates."
                    },
                    {
                        "name": "cargo_check",
                        "description": "Run cargo check for compilation issues",
                        "prompt": "Please run cargo check and analyze any compilation errors or warnings. Suggest fixes."
                    }
                ]
            },
            "go": {
                "customCommands": [
                    {
                        "name": "go_mod_tidy",
                        "description": "Run go mod tidy",
                        "prompt": "Please run go mod tidy and analyze the go.mod file. Suggest dependency updates and optimizations."
                    },
                    {
                        "name": "go_vet",
                        "description": "Run go vet for static analysis",
                        "prompt": "Please run go vet and analyze any issues found. Suggest fixes and improvements."
                    }
                ]
            },
            "ios": {
                "customCommands": [
                    {
                        "name": "swift_analysis",
                        "description": "Analyze Swift code",
                        "prompt": "Please analyze this Swift code for best practices, performance issues, and suggest improvements."
                    },
                    {
                        "name": "ios_architecture",
                        "description": "Suggest iOS architecture improvements",
                        "prompt": "Please analyze the iOS architecture and suggest improvements following MVVM, Clean Architecture, or other best practices."
                    }
                ]
            },
            "android": {
                "customCommands": [
                    {
                        "name": "kotlin_analysis",
                        "description": "Analyze Kotlin code",
                        "prompt": "Please analyze this Kotlin code for best practices, performance issues, and suggest improvements."
                    },
                    {
                        "name": "android_architecture",
                        "description": "Suggest Android architecture improvements",
                        "prompt": "Please analyze the Android architecture and suggest improvements following MVVM, Clean Architecture, or other best practices."
                    }
                ]
            }
        }
        
        return type_configs.get(project_type, {})
    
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
    
    def save_continue_config(self, config: Dict[str, Any]) -> bool:
        """Save Continue.dev configuration"""
        try:
            continue_path = self.project_path / ".continue"
            continue_path.mkdir(exist_ok=True)
            
            config_path = continue_path / "config.json"
            with open(config_path, 'w') as f:
                json.dump(config, f, indent=2)
            
            print("✅ Continue.dev config created")
            return True
        except Exception as e:
            print(f"❌ Failed to save Continue.dev config: {e}")
            return False
    
    def generate_and_save(self, models: List[str] = None, project_type: str = None) -> bool:
        """Generate and save Continue.dev configuration"""
        if project_type is None:
            project_type = self.detect_project_type()
        
        print(f"🔧 Generating Continue.dev config for project type: {project_type}")
        
        # Generate base config
        config = self.generate_continue_config(models)
        
        # Add project-specific config
        project_config = self.generate_project_specific_config(project_type)
        if project_config:
            config["customCommands"].extend(project_config.get("customCommands", []))
        
        return self.save_continue_config(config)
    
    def create_continue_scripts(self) -> bool:
        """Create helper scripts for Continue.dev"""
        print("🔧 Creating Continue.dev helper scripts...")
        
        # Start Continue script
        start_script = """#!/bin/bash
# Start Continue.dev with local LLM

echo "🚀 Starting Continue.dev with local LLM..."

# Check if Ollama is running
if ! pgrep -x "ollama" > /dev/null; then
    echo "📦 Starting Ollama..."
    ollama serve &
    sleep 3
fi

# Start Continue.dev
echo "✅ Continue.dev ready with local LLM"
echo "📋 Available models:"
ollama list
"""
        
        start_path = self.project_path / "start_continue.sh"
        with open(start_path, 'w') as f:
            f.write(start_script)
        
        os.chmod(start_path, 0o755)
        
        # Continue commands script
        commands_script = """#!/bin/bash
# Continue.dev custom commands

echo "🔧 Available Continue.dev commands:"
echo "1. analyze_code - Analyze code using local LLM"
echo "2. explain_code - Explain code functionality"
echo "3. refactor_code - Suggest code refactoring"
echo "4. debug_code - Help debug code issues"
echo "5. optimize_code - Optimize code performance"
echo "6. document_code - Generate code documentation"
echo "7. test_code - Generate test cases"
echo "8. review_code - Code review and suggestions"
echo ""
echo "Usage: Select command in Continue.dev panel"
"""
        
        commands_path = self.project_path / "continue_commands.sh"
        with open(commands_path, 'w') as f:
            f.write(commands_script)
        
        os.chmod(commands_path, 0o755)
        
        print("✅ Continue.dev helper scripts created")
        return True

def main():
    """Main function for CLI usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Continue Config Generator')
    parser.add_argument('--project', default='.', help='Project path')
    parser.add_argument('--models', nargs='+', default=['codellama:7b'], help='Models to configure')
    parser.add_argument('--type', help='Project type (nodejs, python, rust, go, java, ios, android, csharp, php)')
    parser.add_argument('--generate', action='store_true', help='Generate and save config')
    parser.add_argument('--scripts', action='store_true', help='Create helper scripts')
    
    args = parser.parse_args()
    
    generator = ContinueConfigGenerator(args.project)
    
    if args.generate:
        generator.generate_and_save(args.models, args.type)
    elif args.scripts:
        generator.create_continue_scripts()
    else:
        print("Use --generate to generate config")
        print("Use --scripts to create helper scripts")
        print("Use --help for more options")

if __name__ == "__main__":
    main()
