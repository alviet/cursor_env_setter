#!/usr/bin/env python3
"""
GitHub MCP Integration for Cursor
Allows Cursor to interact with GitHub repositories
"""

import os
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, Any, Optional

class GitHubMCPIntegration:
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).resolve()
        self.cursor_config_dir = Path.home() / "Library" / "Application Support" / "Cursor" / "User"
        self.mcp_config_file = self.cursor_config_dir / "settings.json"
        
    def check_github_cli_installed(self) -> bool:
        """Check if GitHub CLI is installed"""
        try:
            result = subprocess.run(["gh", "--version"], capture_output=True, text=True)
            return result.returncode == 0
        except FileNotFoundError:
            return False
    
    def install_github_cli(self) -> bool:
        """Install GitHub CLI"""
        print("📦 Installing GitHub CLI...")
        try:
            # macOS
            if sys.platform == "darwin":
                subprocess.run(["brew", "install", "gh"], check=True)
            # Linux
            elif sys.platform == "linux":
                subprocess.run([
                    "curl", "-fsSL", "https://cli.github.com/packages/githubcli-archive-keyring.gpg"
                ], check=True, stdout=subprocess.PIPE)
                subprocess.run([
                    "sudo", "dd", "of=/usr/share/keyrings/githubcli-archive-keyring.gpg"
                ], check=True, stdin=subprocess.PIPE)
                subprocess.run([
                    "echo", "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main"
                ], check=True, stdout=subprocess.PIPE)
                subprocess.run(["sudo", "apt", "update"], check=True)
                subprocess.run(["sudo", "apt", "install", "gh"], check=True)
            else:
                print("❌ Unsupported platform for automatic GitHub CLI installation")
                return False
            
            print("✅ GitHub CLI installed successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install GitHub CLI: {e}")
            return False
    
    def setup_github_auth(self) -> bool:
        """Setup GitHub authentication"""
        print("🔐 Setting up GitHub authentication...")
        try:
            # Check if already authenticated
            result = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True)
            if result.returncode == 0 and "Logged in" in result.stdout:
                print("✅ GitHub CLI already authenticated")
                return True
            
            # Authenticate
            print("Please authenticate with GitHub...")
            subprocess.run(["gh", "auth", "login"], check=True)
            print("✅ GitHub authentication successful")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ GitHub authentication failed: {e}")
            return False
    
    def create_github_mcp_config(self) -> Dict[str, Any]:
        """Create GitHub MCP configuration"""
        return {
            "mcpServers": {
                "github": {
                    "command": "npx",
                    "args": ["-y", "@modelcontextprotocol/server-github"],
                    "env": {
                        "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}"
                    }
                }
            }
        }
    
    def update_cursor_settings(self) -> bool:
        """Update Cursor settings with GitHub MCP"""
        print("⚙️  Updating Cursor settings with GitHub MCP...")
        
        try:
            # Read existing settings
            if self.mcp_config_file.exists():
                with open(self.mcp_config_file, 'r') as f:
                    settings = json.load(f)
            else:
                settings = {}
            
            # Add GitHub MCP configuration
            if "mcp.servers" not in settings:
                settings["mcp.servers"] = {}
            
            settings["mcp.servers"]["github"] = {
                "command": "npx",
                "args": ["-y", "@modelcontextprotocol/server-github"],
                "env": {
                    "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}"
                }
            }
            
            # Write updated settings
            self.mcp_config_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self.mcp_config_file, 'w') as f:
                json.dump(settings, f, indent=2)
            
            print("✅ Cursor settings updated with GitHub MCP")
            return True
            
        except Exception as e:
            print(f"❌ Failed to update Cursor settings: {e}")
            return False
    
    def create_github_workflow_script(self) -> bool:
        """Create GitHub workflow helper script"""
        script_content = """#!/bin/bash
# GitHub MCP Workflow Helper Script

echo "🔧 GitHub MCP Workflow Helper"
echo "=============================="

# Check GitHub CLI
if ! command -v gh &> /dev/null; then
    echo "❌ GitHub CLI not found. Please install it first:"
    echo "   brew install gh  # macOS"
    echo "   curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg"
    echo "   echo 'deb [arch=\$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main' | sudo tee /etc/apt/sources.list.d/github-cli.list"
    echo "   sudo apt update && sudo apt install gh"
    exit 1
fi

# Check authentication
if ! gh auth status &> /dev/null; then
    echo "🔐 Please authenticate with GitHub:"
    gh auth login
fi

echo "✅ GitHub CLI ready"
echo ""
echo "Available commands:"
echo "  gh repo view          - View current repository"
echo "  gh issue list         - List issues"
echo "  gh pr list            - List pull requests"
echo "  gh pr create          - Create pull request"
echo "  gh issue create       - Create issue"
echo "  gh workflow list      - List workflows"
echo "  gh api repos/{owner}/{repo} - API calls"
echo ""
echo "GitHub MCP is configured in Cursor settings!"
"""
        
        script_path = self.project_path / "github_workflow.sh"
        try:
            with open(script_path, 'w') as f:
                f.write(script_content)
            script_path.chmod(0o755)
            print("✅ GitHub workflow script created")
            return True
        except Exception as e:
            print(f"❌ Failed to create GitHub workflow script: {e}")
            return False
    
    def create_github_token_guide(self) -> bool:
        """Create GitHub token setup guide"""
        guide_content = """# GitHub Token Setup Guide

## 1. Create GitHub Personal Access Token

1. Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Select scopes:
   - `repo` - Full control of private repositories
   - `workflow` - Update GitHub Action workflows
   - `write:packages` - Upload packages to GitHub Package Registry
   - `delete:packages` - Delete packages from GitHub Package Registry
   - `admin:org` - Full control of orgs and teams
   - `admin:public_key` - Full control of user public keys
   - `admin:repo_hook` - Full control of repository hooks
   - `admin:org_hook` - Full control of organization hooks
   - `gist` - Create gists
   - `notifications` - Access notifications
   - `user` - Update ALL user data
   - `delete_repo` - Delete repositories
   - `write:discussion` - Write team discussions
   - `write:packages` - Upload packages to GitHub Package Registry
   - `read:packages` - Download packages from GitHub Package Registry
   - `admin:gpg_key` - Full control of user GPG keys
   - `admin:org` - Full control of orgs and teams

4. Copy the token (you won't see it again!)

## 2. Set Environment Variable

### macOS/Linux:
```bash
export GITHUB_TOKEN="your_token_here"
echo 'export GITHUB_TOKEN="your_token_here"' >> ~/.bashrc
source ~/.bashrc
```

### Windows:
```cmd
setx GITHUB_TOKEN "your_token_here"
```

## 3. Test GitHub MCP

1. Restart Cursor
2. Open Command Palette (Cmd+Shift+P)
3. Type "MCP" to see GitHub MCP tools
4. Try: "List my repositories" or "Create a new issue"

## 4. Available GitHub MCP Commands

- **Repository Management**: List repos, create repos, clone repos
- **Issues**: List issues, create issues, update issues, close issues
- **Pull Requests**: List PRs, create PRs, review PRs, merge PRs
- **Workflows**: List workflows, trigger workflows, view workflow runs
- **Code**: Search code, get file contents, create/update files
- **Collaboration**: List collaborators, manage permissions
- **Releases**: List releases, create releases, manage assets

## 5. Security Notes

- Keep your token secure
- Don't commit it to version control
- Use environment variables
- Rotate tokens regularly
- Use minimal required permissions

## 6. Troubleshooting

### Token not working:
- Check if token has correct permissions
- Verify environment variable is set
- Restart Cursor after setting token

### MCP not showing:
- Check Cursor settings for GitHub MCP configuration
- Verify GitHub CLI is installed and authenticated
- Check Cursor logs for errors

### Permission errors:
- Ensure token has required scopes
- Check repository permissions
- Verify organization access
"""
        
        guide_path = self.project_path / "GITHUB_TOKEN_SETUP.md"
        try:
            with open(guide_path, 'w') as f:
                f.write(guide_content)
            print("✅ GitHub token setup guide created")
            return True
        except Exception as e:
            print(f"❌ Failed to create GitHub token guide: {e}")
            return False
    
    def setup_github_mcp(self) -> bool:
        """Setup complete GitHub MCP integration"""
        print("🚀 Setting up GitHub MCP integration...")
        
        # 1. Check/Install GitHub CLI
        if not self.check_github_cli_installed():
            if not self.install_github_cli():
                print("⚠️  GitHub CLI installation failed. Please install manually.")
                return False
        
        # 2. Setup authentication
        if not self.setup_github_auth():
            print("⚠️  GitHub authentication failed. Please authenticate manually.")
            return False
        
        # 3. Update Cursor settings
        if not self.update_cursor_settings():
            return False
        
        # 4. Create helper scripts
        if not self.create_github_workflow_script():
            return False
        
        # 5. Create setup guide
        if not self.create_github_token_guide():
            return False
        
        print("✅ GitHub MCP integration completed")
        return True

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="GitHub MCP Integration for Cursor")
    parser.add_argument('--project', default='.', help='Project path')
    parser.add_argument('--setup', action='store_true', help='Setup GitHub MCP integration')
    
    args = parser.parse_args()
    
    if args.setup:
        integration = GitHubMCPIntegration(args.project)
        success = integration.setup_github_mcp()
        sys.exit(0 if success else 1)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
