#!/usr/bin/env python3
"""
Verification script to check if LibraryOcean is set up correctly
"""
import sys
import os
from pathlib import Path

def check_imports():
    """Check if all required modules can be imported"""
    print("Checking imports...")
    try:
        from semantic_search import SemanticSearch
        print("✓ semantic_search imported")
    except ImportError as e:
        print(f"✗ semantic_search import failed: {e}")
        return False
    
    try:
        from project_manager import ProjectManager
        print("✓ project_manager imported")
    except ImportError as e:
        print(f"✗ project_manager import failed: {e}")
        return False
    
    try:
        from ai_features import AIFeatures
        print("✓ ai_features imported")
    except ImportError as e:
        print(f"✗ ai_features import failed: {e}")
        return False
    
    return True

def check_directories():
    """Check if required directories exist"""
    print("\nChecking directories...")
    dirs = ['data', 'models']
    all_exist = True
    
    for dir_name in dirs:
        if Path(dir_name).exists():
            print(f"✓ {dir_name}/ exists")
        else:
            print(f"✗ {dir_name}/ missing (will be created automatically)")
            os.makedirs(dir_name, exist_ok=True)
            print(f"  → Created {dir_name}/")
    
    return all_exist

def check_dependencies():
    """Check if required packages are installed"""
    print("\nChecking dependencies...")
    required = [
        'streamlit',
        'pandas',
        'numpy',
        'scikit-learn'
    ]
    
    optional = [
        'faiss',
        'sentence_transformers',
        'transformers'
    ]
    
    missing_required = []
    missing_optional = []
    
    for package in required:
        try:
            __import__(package)
            print(f"✓ {package} installed")
        except ImportError:
            print(f"✗ {package} NOT installed (REQUIRED)")
            missing_required.append(package)
    
    for package in optional:
        try:
            __import__(package)
            print(f"✓ {package} installed")
        except ImportError:
            print(f"⚠ {package} NOT installed (optional, will use fallback)")
            missing_optional.append(package)
    
    if missing_required:
        print(f"\n⚠ Missing required packages: {', '.join(missing_required)}")
        print("  Install with: pip install -r requirements.txt")
        return False
    
    if missing_optional:
        print(f"\n⚠ Missing optional packages: {', '.join(missing_optional)}")
        print("  Some features may use fallback implementations")
    
    return True

def main():
    print("=" * 50)
    print("LibraryOcean Setup Verification")
    print("=" * 50)
    
    all_ok = True
    
    # Check imports
    if not check_imports():
        all_ok = False
    
    # Check directories
    check_directories()
    
    # Check dependencies
    if not check_dependencies():
        all_ok = False
    
    print("\n" + "=" * 50)
    if all_ok:
        print("✓ Setup verification complete! Ready to run.")
        print("\nStart the app with: streamlit run app.py")
    else:
        print("⚠ Setup incomplete. Please fix the issues above.")
    print("=" * 50)
    
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
