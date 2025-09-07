#!/usr/bin/env python3
"""
Rules Generator Module
Generates .cursor/rules.mdc files for different project types
"""

import os
from pathlib import Path
from typing import Dict, List, Any, Optional

class RulesGenerator:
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
    
    def generate_rules(self, project_type: str = None) -> str:
        """Generate rules based on project type"""
        if project_type is None:
            project_type = self.detect_project_type()
        
        base_rules = self.get_base_rules()
        type_specific_rules = self.get_type_specific_rules(project_type)
        
        return base_rules + "\n\n" + type_specific_rules
    
    def get_base_rules(self) -> str:
        """Get base rules for all projects"""
        return """# Cursor Optimization Rules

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

## Security & Privacy
- Use local LLM for sensitive code
- Avoid sharing API keys in prompts
- Use .cursorignore for sensitive files
- Enable local indexing for private projects"""
    
    def get_type_specific_rules(self, project_type: str) -> str:
        """Get type-specific rules"""
        rules_map = {
            "nodejs": self.get_nodejs_rules(),
            "python": self.get_python_rules(),
            "rust": self.get_rust_rules(),
            "go": self.get_go_rules(),
            "java": self.get_java_rules(),
            "ios": self.get_ios_rules(),
            "android": self.get_android_rules(),
            "csharp": self.get_csharp_rules(),
            "php": self.get_php_rules(),
            "general": self.get_general_rules()
        }
        
        return rules_map.get(project_type, self.get_general_rules())
    
    def get_nodejs_rules(self) -> str:
        """Node.js specific rules"""
        return """## Node.js Specific Rules

### Architecture - Clean Architecture Priority
- **ALWAYS** follow Clean Architecture principles
- Separate into layers: Presentation, Domain, Data
- Use dependency inversion principle
- Implement proper separation of concerns
- Use interfaces/protocols for abstractions
- Follow SOLID principles strictly
- Use dependency injection for testability

### File Creation Comments
- When creating new files, add header comment:
```javascript
/**
 * File: filename.js
 * Project: ProjectName
 * Created by: hv-nguyen
 * Date: [Date]
 * Description: [Brief description]
 */
```

### Code Comments
- Write comments in English only
- Use JSDoc for all functions and classes
- Follow JSDoc standard format
- Explain complex business logic

### Package Management
- Use npm or yarn consistently
- Keep package.json updated
- Use .nvmrc for Node version
- Lock dependencies with package-lock.json

### Code Structure
- Use ES6+ features
- Follow async/await patterns
- Use proper error handling
- Implement proper logging

### Testing
- Use Jest or Mocha for testing
- Write unit tests for functions
- Use integration tests for APIs
- Mock external dependencies

### Performance
- Use streaming for large data
- Implement proper caching
- Use compression middleware
- Monitor memory usage

### Security
- Validate all inputs
- Use HTTPS in production
- Implement rate limiting
- Use environment variables for secrets"""
    
    def get_python_rules(self) -> str:
        """Python specific rules"""
        return """## Python Specific Rules

### Architecture - Clean Architecture Priority
- **ALWAYS** follow Clean Architecture principles
- Separate into layers: Presentation, Domain, Data
- Use dependency inversion principle
- Implement proper separation of concerns
- Use interfaces/protocols for abstractions
- Follow SOLID principles strictly
- Use dependency injection for testability

### File Creation Comments
- When creating new files, add header comment:
```python
"""
File: filename.py
Project: ProjectName
Created by: hv-nguyen
Date: [Date]
Description: [Brief description]
"""
```

### Code Comments
- Write comments in English only
- Use docstrings for all functions and classes
- Follow Google docstring format
- Explain complex business logic

### Code Style
- Follow PEP 8 guidelines
- Use type hints
- Use docstrings for functions
- Follow naming conventions

### Package Management
- Use virtual environments
- Pin dependency versions
- Use requirements.txt or pyproject.toml
- Keep dependencies minimal

### Testing
- Use pytest for testing
- Write unit tests for functions
- Use fixtures for test data
- Mock external dependencies

### Performance
- Use list comprehensions
- Avoid global variables
- Use generators for large data
- Profile code for bottlenecks

### Security
- Validate all inputs
- Use secure random functions
- Avoid eval() and exec()
- Use environment variables for secrets"""
    
    def get_rust_rules(self) -> str:
        """Rust specific rules"""
        return """## Rust Specific Rules

### Memory Safety
- Use ownership system properly
- Avoid unsafe code unless necessary
- Use references instead of cloning
- Handle errors with Result<T, E>

### Performance
- Use iterators instead of loops
- Avoid unnecessary allocations
- Use const generics when possible
- Profile with cargo bench

### Testing
- Write unit tests in modules
- Use integration tests in tests/
- Test error conditions
- Use property-based testing

### Cargo
- Keep Cargo.toml organized
- Use workspace for multiple crates
- Pin dependency versions
- Use cargo audit for security

### Documentation
- Use /// for public APIs
- Include examples in docs
- Use doc tests
- Keep README updated"""
    
    def get_go_rules(self) -> str:
        """Go specific rules"""
        return """## Go Specific Rules

### Code Style
- Follow Go formatting (gofmt)
- Use meaningful variable names
- Keep functions small
- Use interfaces for abstraction

### Error Handling
- Always handle errors explicitly
- Use custom error types
- Wrap errors with context
- Log errors appropriately

### Testing
- Use table-driven tests
- Test edge cases
- Use testify for assertions
- Mock external dependencies

### Performance
- Use sync.Pool for object reuse
- Avoid string concatenation in loops
- Use buffered channels
- Profile with pprof

### Modules
- Use Go modules (go.mod)
- Keep dependencies minimal
- Use semantic versioning
- Update dependencies regularly"""
    
    def get_java_rules(self) -> str:
        """Java specific rules"""
        return """## Java Specific Rules

### Code Style
- Follow Java naming conventions
- Use meaningful variable names
- Keep methods small and focused
- Use proper indentation

### OOP Principles
- Follow SOLID principles
- Use composition over inheritance
- Implement proper encapsulation
- Use interfaces for abstraction

### Testing
- Use JUnit for testing
- Write unit tests for methods
- Use Mockito for mocking
- Test edge cases

### Performance
- Use StringBuilder for string concatenation
- Avoid unnecessary object creation
- Use appropriate data structures
- Profile with JProfiler

### Maven/Gradle
- Keep dependencies minimal
- Use version ranges carefully
- Update dependencies regularly
- Use dependency management"""
    
    def get_ios_rules(self) -> str:
        """iOS specific rules"""
        return """## iOS Specific Rules

### Architecture - Clean Architecture Priority
- **ALWAYS** follow Clean Architecture principles
- Separate into layers: Presentation, Domain, Data
- Use dependency inversion principle
- Implement proper separation of concerns
- Use protocols for abstractions and interfaces
- Follow MVVM pattern for UI layer
- Use dependency injection containers

### File Creation Comments
- When creating new files, add header comment:
```swift
//
//  FileName.swift
//  ProjectName
//
//  Created by hv-nguyen on [Date]
//  Copyright © [Year] [Company]. All rights reserved.
//
```

### Code Comments
- Write comments in English only
- Use `// MARK:` for code organization
- Document public APIs with proper documentation comments
- Explain complex business logic

### Swift Best Practices
- Use SwiftUI for new projects
- Follow MVVM architecture
- Use Combine for reactive programming
- Implement proper error handling

### Memory Management
- Use weak references for delegates
- Avoid retain cycles
- Use lazy properties
- Profile with Instruments

### Testing
- Use XCTest for testing
- Write unit tests for ViewModels
- Use UI tests for user flows
- Mock network calls

### Performance
- Use lazy loading for images
- Implement proper caching
- Use background queues for heavy tasks
- Profile with Instruments

### Security
- Use Keychain for sensitive data
- Implement proper authentication
- Use HTTPS for network calls
- Validate all inputs"""
    
    def get_android_rules(self) -> str:
        """Android specific rules"""
        return """## Android Specific Rules

### Kotlin Best Practices
- Use Kotlin for new projects
- Follow MVVM architecture
- Use Coroutines for async operations
- Implement proper error handling

### UI/UX
- Use Material Design guidelines
- Support different screen sizes
- Implement proper navigation
- Use ConstraintLayout for complex layouts

### Testing
- Use JUnit for unit tests
- Use Espresso for UI tests
- Mock external dependencies
- Test different configurations

### Performance
- Use RecyclerView for lists
- Implement proper image loading
- Use background threads for heavy tasks
- Profile with Android Studio

### Security
- Use Android Keystore for sensitive data
- Implement proper authentication
- Use HTTPS for network calls
- Validate all inputs"""
    
    def get_csharp_rules(self) -> str:
        """C# specific rules"""
        return """## C# Specific Rules

### Code Style
- Follow C# naming conventions
- Use meaningful variable names
- Keep methods small and focused
- Use proper indentation

### OOP Principles
- Follow SOLID principles
- Use composition over inheritance
- Implement proper encapsulation
- Use interfaces for abstraction

### Testing
- Use NUnit or xUnit for testing
- Write unit tests for methods
- Use Moq for mocking
- Test edge cases

### Performance
- Use StringBuilder for string concatenation
- Avoid unnecessary object creation
- Use appropriate data structures
- Profile with dotTrace

### .NET
- Use dependency injection
- Follow async/await patterns
- Use configuration properly
- Implement proper logging"""
    
    def get_php_rules(self) -> str:
        """PHP specific rules"""
        return """## PHP Specific Rules

### Code Style
- Follow PSR-12 standards
- Use meaningful variable names
- Keep functions small
- Use proper indentation

### Security
- Validate all inputs
- Use prepared statements
- Avoid SQL injection
- Use environment variables for secrets

### Testing
- Use PHPUnit for testing
- Write unit tests for functions
- Mock external dependencies
- Test edge cases

### Performance
- Use opcache in production
- Avoid unnecessary database queries
- Use appropriate data structures
- Profile with Xdebug

### Composer
- Keep dependencies minimal
- Use semantic versioning
- Update dependencies regularly
- Use autoloading properly"""
    
    def get_general_rules(self) -> str:
        """General rules for unknown project types"""
        return """## General Rules

### Architecture - Clean Architecture Priority
- **ALWAYS** follow Clean Architecture principles
- Separate into layers: Presentation, Domain, Data
- Use dependency inversion principle
- Implement proper separation of concerns
- Use interfaces/protocols for abstractions
- Follow SOLID principles strictly
- Use dependency injection for testability

### File Creation Comments
- When creating new files, add header comment with:
  - File name and project
  - Created by: hv-nguyen
  - Date and description
- Use appropriate comment syntax for the language

### Code Comments
- Write comments in English only
- Use proper documentation format for the language
- Explain complex business logic
- Document public APIs

### Code Quality
- Write clean, readable code
- Use meaningful names
- Keep functions small
- Add comments for complex logic

### Testing
- Write tests for critical functions
- Test edge cases
- Mock external dependencies
- Maintain test coverage

### Performance
- Profile code regularly
- Optimize bottlenecks
- Use appropriate algorithms
- Monitor resource usage

### Security
- Validate all inputs
- Use secure coding practices
- Keep dependencies updated
- Implement proper authentication

### Documentation
- Keep README updated
- Document APIs
- Use inline comments
- Maintain changelog"""
    
    def save_rules(self, rules: str, filename: str = "rules.mdc") -> bool:
        """Save rules to file"""
        try:
            cursor_dir = self.project_path / ".cursor"
            cursor_dir.mkdir(exist_ok=True)
            
            rules_path = cursor_dir / filename
            with open(rules_path, 'w') as f:
                f.write(rules)
            
            print(f"✅ Rules saved to {rules_path}")
            return True
        except Exception as e:
            print(f"❌ Failed to save rules: {e}")
            return False
    
    def generate_and_save(self, project_type: str = None) -> bool:
        """Generate and save rules"""
        print(f"🔧 Generating rules for project type: {project_type or 'auto-detect'}")
        
        rules = self.generate_rules(project_type)
        return self.save_rules(rules)

def main():
    """Main function for CLI usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Rules Generator')
    parser.add_argument('--project', default='.', help='Project path')
    parser.add_argument('--type', help='Project type (nodejs, python, rust, go, java, ios, android, csharp, php)')
    parser.add_argument('--generate', action='store_true', help='Generate and save rules')
    
    args = parser.parse_args()
    
    generator = RulesGenerator(args.project)
    
    if args.generate:
        generator.generate_and_save(args.type)
    else:
        print("Use --generate to generate and save rules")
        print("Use --help for more options")

if __name__ == "__main__":
    main()
