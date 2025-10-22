#!/usr/bin/env python3
"""
Setup script for Personal AI Tutor
"""

import os
import sys
import subprocess

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_requirements():
    """Install required packages"""
    try:
        print("📦 Installing requirements...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def check_api_key():
    """Check if Google API key is set"""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("⚠️  GOOGLE_API_KEY environment variable not set")
        print("   Please set it with: export GOOGLE_API_KEY='your-api-key-here'")
        print("   Get your API key from: https://makersuite.google.com/app/apikey")
        return False
    print("✅ Google API key is configured")
    return True

def create_data_directory():
    """Create user_data directory"""
    try:
        os.makedirs("user_data", exist_ok=True)
        print("✅ Created user_data directory")
        return True
    except Exception as e:
        print(f"❌ Failed to create user_data directory: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Personal AI Tutor Setup")
    print("=" * 30)
    
    success = True
    
    # Check Python version
    if not check_python_version():
        success = False
    
    # Install requirements
    if not install_requirements():
        success = False
    
    # Check API key
    if not check_api_key():
        success = False
    
    # Create data directory
    if not create_data_directory():
        success = False
    
    print("\n" + "=" * 30)
    if success:
        print("🎉 Setup completed successfully!")
        print("\nNext steps:")
        print("1. Set your Google API key: export GOOGLE_API_KEY='your-key'")
        print("2. Run the demo: python demo.py")
        print("3. Start using the AI tutor!")
    else:
        print("❌ Setup failed. Please fix the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
