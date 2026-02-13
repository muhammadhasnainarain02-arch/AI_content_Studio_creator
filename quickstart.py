"""
Quick Start Guide for AI Content Creator Studio
Run this file to get up and running in seconds!
"""

import os
import sys
import subprocess
from pathlib import Path


def print_header():
    """Print welcome header"""
    print("\n" + "="*60)
    print("  🤖 AI Content Creator Studio - Quick Start Guide")
    print("="*60 + "\n")


def check_python_version():
    """Check if Python version is 3.8 or higher"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ is required!")
        print(f"   Your version: {sys.version_info.major}.{sys.version_info.minor}")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True


def install_requirements():
    """Install required packages from requirements.txt"""
    print("\n📦 Installing dependencies...")
    
    try:
        requirements_file = Path(__file__).parent / "requirements.txt"
        
        if not requirements_file.exists():
            print("❌ requirements.txt not found!")
            return False
        
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", str(requirements_file)
        ])
        
        print("✅ Dependencies installed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error installing dependencies: {str(e)}")
        return False


def check_structure():
    """Check if all necessary files exist"""
    print("\n📁 Checking project structure...")
    
    required_files = [
        "app.py",
        "config.py",
        "requirements.txt",
        "README.md",
        "utils/__init__.py",
        "utils/content_generator.py",
    ]
    
    all_exist = True
    base_path = Path(__file__).parent
    
    for file in required_files:
        file_path = base_path / file
        if file_path.exists():
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} (missing)")
            all_exist = False
    
    return all_exist


def main():
    """Main quick start function"""
    print_header()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check project structure
    if not check_structure():
        print("\n❌ Some project files are missing!")
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n❌ Failed to install dependencies")
        sys.exit(1)
    
    # Success message
    print("\n" + "="*60)
    print("✅ Setup completed successfully!")
    print("="*60 + "\n")
    
    print("📖 Next steps:\n")
    print("1. Run the application:")
    print("   streamlit run app.py\n")
    print("2. Open your browser to: http://localhost:8501\n")
    print("3. Start generating amazing content!\n")
    
    print("📚 For more information, see README.md\n")
    
    # Ask if user wants to run now
    response = input("Would you like to run the app now? (y/n): ").strip().lower()
    
    if response == 'y':
        print("\n🚀 Starting Streamlit app...\n")
        os.system("streamlit run app.py")
    else:
        print("\n👋 Goodbye! Run 'streamlit run app.py' when you're ready.\n")


if __name__ == "__main__":
    main()
