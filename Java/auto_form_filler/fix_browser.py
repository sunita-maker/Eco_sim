"""
Browser Setup Fix Script
Automatically fixes common browser setup issues
"""
import subprocess
import sys
import os
import shutil
from pathlib import Path

def run_command(command, description):
    """Run a command and return success status"""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} - Success")
            return True
        else:
            print(f"❌ {description} - Failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ {description} - Error: {str(e)}")
        return False

def fix_python_packages():
    """Fix Python package issues"""
    print("\n" + "=" * 50)
    print("FIXING PYTHON PACKAGES")
    print("=" * 50)
    
    # Upgrade pip first
    run_command(f"{sys.executable} -m pip install --upgrade pip", "Upgrading pip")
    
    # Install/upgrade required packages
    packages = [
        "selenium>=4.15.0",
        "webdriver-manager>=4.0.0",
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.0",
        "lxml>=4.9.0",
        "openai>=1.3.0",
        "google-generativeai>=0.3.0",
        "python-dotenv>=1.0.0",
        "pandas>=2.1.0"
    ]
    
    success = True
    for package in packages:
        if not run_command(f"{sys.executable} -m pip install --upgrade {package}", f"Installing {package}"):
            success = False
    
    return success

def fix_webdriver_cache():
    """Clear WebDriver cache and reinstall"""
    print("\n" + "=" * 50)
    print("FIXING WEBDRIVER CACHE")
    print("=" * 50)
    
    # Clear WebDriver cache
    try:
        from webdriver_manager.core.utils import ChromeType
        from webdriver_manager.chrome import ChromeDriverManager
        
        # Clear cache
        cache_path = os.path.expanduser("~/.wdm")
        if os.path.exists(cache_path):
            shutil.rmtree(cache_path)
            print("✅ Cleared WebDriver cache")
        
        # Force reinstall ChromeDriver
        print("🔧 Reinstalling ChromeDriver...")
        driver_path = ChromeDriverManager().install()
        print(f"✅ ChromeDriver installed at: {driver_path}")
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to fix WebDriver cache: {str(e)}")
        return False

def fix_chrome_permissions():
    """Fix Chrome permissions and settings"""
    print("\n" + "=" * 50)
    print("FIXING CHROME PERMISSIONS")
    print("=" * 50)
    
    # Check if Chrome is running and kill it
    try:
        if os.name == 'nt':  # Windows
            subprocess.run("taskkill /f /im chrome.exe", shell=True, capture_output=True)
            subprocess.run("taskkill /f /im chromedriver.exe", shell=True, capture_output=True)
        else:  # Linux/Mac
            subprocess.run("pkill -f chrome", shell=True, capture_output=True)
            subprocess.run("pkill -f chromedriver", shell=True, capture_output=True)
        
        print("✅ Killed existing Chrome processes")
    except:
        print("⚠️ Could not kill Chrome processes (may not be running)")
    
    return True

def create_test_script():
    """Create a simple test script to verify the fix"""
    print("\n" + "=" * 50)
    print("CREATING TEST SCRIPT")
    print("=" * 50)
    
    test_script = '''
import sys
sys.path.append('.')

from main import AutoFormFiller

def test_browser_setup():
    app = AutoFormFiller()
    try:
        if app.setup_browser():
            print("✅ Browser setup successful!")
            app.close()
            return True
        else:
            print("❌ Browser setup failed!")
            return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    test_browser_setup()
'''
    
    try:
        with open('test_setup.py', 'w') as f:
            f.write(test_script)
        print("✅ Test script created: test_setup.py")
        return True
    except Exception as e:
        print(f"❌ Failed to create test script: {str(e)}")
        return False

def main():
    """Run all fixes"""
    print("AUTO FORM FILLER - BROWSER SETUP FIX")
    print("=" * 60)
    
    fixes = [
        ("Python Packages", fix_python_packages),
        ("Chrome Permissions", fix_chrome_permissions),
        ("WebDriver Cache", fix_webdriver_cache),
        ("Test Script", create_test_script)
    ]
    
    results = []
    for fix_name, fix_func in fixes:
        try:
            result = fix_func()
            results.append((fix_name, result))
        except Exception as e:
            print(f"❌ {fix_name} fix crashed: {str(e)}")
            results.append((fix_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("FIX SUMMARY")
    print("=" * 60)
    
    passed = 0
    for fix_name, result in results:
        status = "✅ SUCCESS" if result else "❌ FAILED"
        print(f"{fix_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nFixed: {passed}/{len(results)} issues")
    
    if passed == len(results):
        print("\n🎉 All fixes applied successfully!")
        print("\nNext steps:")
        print("1. Run: python test_setup.py")
        print("2. If successful, run: python gui.py")
    else:
        print("\n⚠️ Some fixes failed. Please check the errors above.")
        print("\nManual fixes you can try:")
        print("1. Install Chrome manually: https://www.google.com/chrome/")
        print("2. Run as administrator")
        print("3. Disable antivirus temporarily")
        print("4. Check firewall settings")

if __name__ == "__main__":
    main()
