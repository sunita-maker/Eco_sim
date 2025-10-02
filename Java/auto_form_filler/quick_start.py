"""
Quick Start Script for Auto Google Form Filler
This script will help you get started quickly
"""
import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required!")
        print(f"Current version: {sys.version}")
        return False
    else:
        print(f"✅ Python {sys.version.split()[0]} is compatible")
        return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"], check=True)
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
        print("✅ Packages installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install packages: {e}")
        return False

def check_chrome():
    """Check if Chrome is installed"""
    print("\n🌐 Checking Chrome installation...")
    
    # Check common Chrome paths
    chrome_paths = [
        "chrome",
        "google-chrome",
        "google-chrome-stable",
        "chromium"
    ]
    
    for path in chrome_paths:
        if shutil.which(path):
            print(f"✅ Chrome found: {path}")
            return True
    
    # Check Windows-specific paths
    if os.name == 'nt':
        windows_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
        ]
        
        for path in windows_paths:
            if os.path.exists(path):
                print(f"✅ Chrome found: {path}")
                return True
    
    print("❌ Chrome not found!")
    print("Please install Google Chrome from: https://www.google.com/chrome/")
    return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    print("\n⚙️ Setting up configuration...")
    
    if not os.path.exists('.env'):
        if os.path.exists('env_example.txt'):
            shutil.copy('env_example.txt', '.env')
            print("✅ Created .env file from template")
            print("📝 Please edit .env file to add your API keys (optional)")
        else:
            print("⚠️ env_example.txt not found, skipping .env creation")
    else:
        print("✅ .env file already exists")

def test_browser_setup():
    """Test if browser setup works"""
    print("\n🧪 Testing browser setup...")
    
    try:
        from main import AutoFormFiller
        
        app = AutoFormFiller()
        if app.setup_browser():
            print("✅ Browser setup successful!")
            app.close()
            return True
        else:
            print("❌ Browser setup failed!")
            return False
    except Exception as e:
        print(f"❌ Browser test failed: {str(e)}")
        return False

def main():
    """Main quick start function"""
    print("🚀 AUTO GOOGLE FORM FILLER - QUICK START")
    print("=" * 50)
    
    steps = [
        ("Python Version", check_python_version),
        ("Install Packages", install_requirements),
        ("Chrome Installation", check_chrome),
        ("Configuration", create_env_file),
        ("Browser Test", test_browser_setup)
    ]
    
    all_passed = True
    for step_name, step_func in steps:
        if not step_func():
            all_passed = False
            if step_name == "Chrome Installation":
                print("\n❌ Chrome installation is required to continue.")
                print("Please install Chrome and run this script again.")
                return
            elif step_name == "Browser Test":
                print("\n⚠️ Browser setup failed. Try running: python fix_browser.py")
                break
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 SETUP COMPLETE!")
        print("\nYou can now use the Auto Google Form Filler:")
        print("• GUI Mode: python gui.py")
        print("• Command Line: python main.py <form-url>")
        print("• Test: python test_browser.py")
    else:
        print("⚠️ SETUP INCOMPLETE")
        print("\nPlease fix the issues above and run this script again.")
        print("For help, run: python fix_browser.py")

if __name__ == "__main__":
    main()
