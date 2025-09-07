#!/usr/bin/env python3
"""
Quick Install Script
One-line installation for Cursor optimization
"""

import os
import sys
import subprocess
from pathlib import Path

def quick_install(project_path: str = "."):
    """Quick install all Cursor optimizations"""
    print("🚀 Quick Installing Cursor Optimizer...")
    
    # Change to project directory
    project_path = Path(project_path).resolve()
    os.chdir(project_path)
    
    try:
        # Run unified installer
        result = subprocess.run([
            sys.executable, "unified_cursor_installer.py", "--install-all"
        ], check=True)
        
        print("✅ Quick installation completed!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Quick installation failed: {e}")
        return False

def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Quick Cursor Optimizer Install')
    parser.add_argument('--project', default='.', help='Project path to optimize')
    
    args = parser.parse_args()
    
    success = quick_install(args.project)
    
    if success:
        print("\n🎉 Installation successful!")
        print("📖 See CURSOR_OPTIMIZATION_SUMMARY.md for details")
    else:
        print("\n❌ Installation failed!")
        print("🔧 Try running: python3 unified_cursor_installer.py --install-all")
        sys.exit(1)

if __name__ == "__main__":
    main()
