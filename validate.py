#!/usr/bin/env python3
"""
Validation script for GitHub MCP Server
Tests that all dependencies are installed and the server can start correctly
"""

import sys
import os
from pathlib import Path


def check_python_version():
    """Check if Python version is compatible"""
    print("🔍 Checking Python version...")
    if sys.version_info < (3, 9):
        print(f"❌ Python 3.9+ required, but you have {sys.version}")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    return True


def check_directory_structure():
    """Check if all required files exist"""
    print("\n🔍 Checking directory structure...")
    required_files = [
        "server.py",
        "requirements.txt",
        ".env.example",
        "README.md",
        "QUICKSTART.md",
    ]

    base_dir = Path(__file__).parent
    all_exist = True

    for file in required_files:
        path = base_dir / file
        if path.exists():
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} (missing)")
            all_exist = False

    return all_exist


def check_env_file():
    """Check if .env file exists and is configured"""
    print("\n🔍 Checking .env file...")
    env_path = Path(__file__).parent / ".env"

    if not env_path.exists():
        print("  ⚠️  .env file not found")
        print("     Run: cp .env.example .env")
        return False

    with open(env_path, "r") as f:
        content = f.read()
        if "your_github_token_here" in content or not content.strip():
            print("  ⚠️  .env file exists but GITHUB_TOKEN is not set")
            print("     Please add your GitHub token to .env")
            return False

    print("  ✅ .env file configured")
    return True


def check_dependencies():
    """Check if required Python packages are installed"""
    print("\n🔍 Checking Python dependencies...")

    required_packages = {
        "mcp": "1.0.5",
        "github": "PyGithub 2.1.1",
        "pydantic": "2.5.0",
        "dotenv": "python-dotenv 1.0.0",
    }

    all_installed = True

    for import_name, package_info in required_packages.items():
        try:
            mod = __import__(import_name)
            if hasattr(mod, "__version__"):
                version = mod.__version__
                print(f"  ✅ {package_info} - {version}")
            else:
                print(f"  ✅ {package_info}")
        except ImportError:
            print(f"  ❌ {package_info} (not installed)")
            all_installed = False

    if not all_installed:
        print("\n   Run: pip install -r requirements.txt")

    return all_installed


def check_server_syntax():
    """Check if server.py has valid syntax"""
    print("\n🔍 Checking server.py syntax...")

    server_path = Path(__file__).parent / "server.py"

    try:
        with open(server_path, "r") as f:
            compile(f.read(), str(server_path), "exec")
        print("  ✅ server.py syntax is valid")
        return True
    except SyntaxError as e:
        print(f"  ❌ Syntax error in server.py: {e}")
        return False


def check_github_api():
    """Try to initialize GitHub client (requires valid token)"""
    print("\n🔍 Checking GitHub API connection...")

    from dotenv import load_dotenv
    from github import Github, GithubException

    load_dotenv()
    token = os.getenv("GITHUB_TOKEN")

    if not token or token == "your_github_token_here":
        print("  ⚠️  GITHUB_TOKEN not configured in .env")
        print("     Add your token to .env to test API connection")
        return False

    try:
        gh = Github(token)
        user = gh.get_user()
        print(f"  ✅ GitHub API connection successful")
        print(f"     Authenticated as: {user.login}")
        return True
    except GithubException as e:
        print(f"  ❌ GitHub API error: {e}")
        return False


def main():
    """Run all checks"""
    print("=" * 60)
    print("📋 GitHub MCP Server - Validation Script")
    print("=" * 60)

    checks = [
        ("Python Version", check_python_version),
        ("Directory Structure", check_directory_structure),
        ("Environment File", check_env_file),
        ("Dependencies", check_dependencies),
        ("Server Syntax", check_server_syntax),
        ("GitHub API", check_github_api),
    ]

    results = []

    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"\n❌ Error during {check_name}: {e}")
            results.append((check_name, False))

    # Summary
    print("\n" + "=" * 60)
    print("📊 Validation Summary")
    print("=" * 60)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {check_name}")

    print("=" * 60)
    print(f"\nResult: {passed}/{total} checks passed")

    if passed == total:
        print("\n🎉 All checks passed! You're ready to run the server.")
        print("\nTo start the server, run:")
        print("  python server.py")
        return 0
    else:
        failed = total - passed
        print(f"\n⚠️  {failed} check(s) failed. Please review the issues above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

