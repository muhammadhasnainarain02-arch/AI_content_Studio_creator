#!/usr/bin/env python3
"""
Setup Verification Script - Verify AI Content Creator Studio Installation
Run this script to verify that everything is installed and configured correctly
"""

import os
import sys
import subprocess
from pathlib import Path


class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def print_section(title):
    """Print a section header"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*60}{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.CYAN}{title:^60}{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'='*60}{Colors.ENDC}\n")


def print_check(item, status, message=""):
    """Print a check item with status"""
    status_symbol = f"{Colors.GREEN}✓{Colors.ENDC}" if status else f"{Colors.RED}✗{Colors.ENDC}"
    print(f"  {status_symbol} {item}")
    if message:
        print(f"    {Colors.YELLOW}{message}{Colors.ENDC}")


def verify_python():
    """Verify Python installation and version"""
    print_section("Python Installation")
    
    try:
        version = sys.version_info
        py_version = f"{version.major}.{version.minor}.{version.micro}"
        
        if version >= (3, 8):
            print_check("Python 3.8+", True, f"Version {py_version} ✓")
            return True
        else:
            print_check("Python 3.8+", False, f"Version {py_version} is too old. Need 3.8+")
            return False
    except Exception as e:
        print_check("Python Version Check", False, str(e))
        return False


def verify_pip():
    """Verify pip installation"""
    print_section("Package Manager")
    
    try:
        result = subprocess.run([sys.executable, "-m", "pip", "--version"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            version = result.stdout.strip()
            print_check("pip installed", True, version)
            return True
        else:
            print_check("pip installed", False, "pip not found")
            return False
    except Exception as e:
        print_check("pip Check", False, str(e))
        return False


def verify_files():
    """Verify all required files exist"""
    print_section("Project Files")
    
    required_files = {
        "Core Application": [
            "app.py",
            "config.py",
        ],
        "Utilities": [
            "utils/__init__.py",
            "utils/content_generator.py",
        ],
        "Configuration": [
            "requirements.txt",
            ".gitignore",
        ],
        "Documentation": [
            "README.md",
            "INSTALL.md",
            "CUSTOMIZATION.md",
            "EXAMPLES.md",
            "PROJECT_SUMMARY.md",
        ],
        "Setup Scripts": [
            "quickstart.py",
        ],
    }
    
    base_path = Path(__file__).parent
    all_present = True
    
    for category, files in required_files.items():
        print(f"  {Colors.BOLD}{category}{Colors.ENDC}")
        for file in files:
            file_path = base_path / file
            exists = file_path.exists()
            print_check(file, exists)
            if not exists:
                all_present = False
        print()
    
    return all_present


def verify_dependencies():
    """Verify required packages are installed"""
    print_section("Python Dependencies")
    
    required_packages = {
        "streamlit": "1.28.1",
        "python-dotenv": "1.0.0",
    }
    
    all_installed = True
    
    for package, version in required_packages.items():
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "show", package],
                capture_output=True, text=True
            )
            
            if result.returncode == 0:
                # Extract version from pip show output
                for line in result.stdout.split('\n'):
                    if line.startswith('Version:'):
                        installed_version = line.split()[-1]
                        print_check(f"{package}", True, f"Version {installed_version}")
                        break
            else:
                print_check(f"{package}", False, "Not installed")
                all_installed = False
        except Exception as e:
            print_check(f"{package}", False, str(e))
            all_installed = False
    
    return all_installed


def verify_streamlit():
    """Verify Streamlit command is available"""
    print_section("Streamlit Configuration")
    
    try:
        result = subprocess.run(["streamlit", "--version"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            version = result.stdout.strip()
            print_check("streamlit command", True, version)
            return True
        else:
            print_check("streamlit command", False, "Streamlit not in PATH")
            return False
    except Exception as e:
        print_check("streamlit command", False, "Streamlit not found in system PATH")
        return False


def verify_code_integrity():
    """Verify code files are readable and not corrupted"""
    print_section("Code Integrity")
    
    critical_files = [
        "app.py",
        "config.py",
        "utils/content_generator.py",
    ]
    
    base_path = Path(__file__).parent
    all_ok = True
    
    for file in critical_files:
        file_path = base_path / file
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if len(content) > 100:  # Check file has substantial content
                    print_check(f"{file}", True, f"{len(content)} bytes")
                else:
                    print_check(f"{file}", False, "File appears empty or corrupted")
                    all_ok = False
        except Exception as e:
            print_check(f"{file}", False, str(e))
            all_ok = False
    
    return all_ok


def verify_documentation():
    """Verify documentation files are complete"""
    print_section("Documentation")
    
    docs = [
        ("README.md", "Main documentation"),
        ("INSTALL.md", "Installation guide"),
        ("CUSTOMIZATION.md", "Customization guide"),
        ("EXAMPLES.md", "Usage examples"),
        ("PROJECT_SUMMARY.md", "Project overview"),
    ]
    
    base_path = Path(__file__).parent
    all_present = True
    
    for doc_file, description in docs:
        doc_path = base_path / doc_file
        exists = doc_path.exists()
        print_check(f"{doc_file}", exists, description)
        if not exists:
            all_present = False
    
    return all_present


def print_summary(results):
    """Print verification summary"""
    print_section("Verification Summary")
    
    all_passed = all(results.values())
    
    print(f"\n{Colors.BOLD}Verification Results:{Colors.ENDC}\n")
    for check, passed in results.items():
        status = f"{Colors.GREEN}PASS{Colors.ENDC}" if passed else f"{Colors.RED}FAIL{Colors.ENDC}"
        print(f"  {check}: {status}")
    
    print(f"\n{Colors.BOLD}Overall Status:{Colors.ENDC}")
    
    if all_passed:
        print(f"  {Colors.GREEN}{Colors.BOLD}✓ All checks passed!{Colors.ENDC}")
        print(f"\n{Colors.BOLD}Your installation is ready to use!{Colors.ENDC}")
        print(f"\n{Colors.CYAN}Next steps:{Colors.ENDC}")
        print("  1. Run: python quickstart.py")
        print("  2. Or directly run: streamlit run app.py")
        print("  3. Open browser to: http://localhost:8501")
    else:
        print(f"  {Colors.RED}{Colors.BOLD}✗ Some checks failed{Colors.ENDC}")
        print(f"\n{Colors.YELLOW}Please fix the issues above before running the app.{Colors.ENDC}")
        print(f"See INSTALL.md for troubleshooting help.")
    
    return all_passed


def main():
    """Main verification function"""
    
    # Print header
    print(f"\n{Colors.BOLD}{Colors.HEADER}")
    print("╔" + "="*58 + "╗")
    print("║  AI Content Creator Studio - Setup Verification Script  ║")
    print("╚" + "="*58 + "╝")
    print(f"{Colors.ENDC}\n")
    
    # Run all verifications
    results = {
        "Python Installation": verify_python(),
        "Package Manager (pip)": verify_pip(),
        "Project Files": verify_files(),
        "Python Dependencies": verify_dependencies(),
        "Streamlit Command": verify_streamlit(),
        "Code Integrity": verify_code_integrity(),
        "Documentation": verify_documentation(),
    }
    
    # Print summary
    success = print_summary(results)
    
    # Print footer
    print(f"\n{Colors.CYAN}{'='*60}{Colors.ENDC}\n")
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
