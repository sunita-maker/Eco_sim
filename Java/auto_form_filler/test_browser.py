"""
Browser Setup Test Script
Run this to diagnose browser setup issues
"""
import sys
import os
import subprocess
import shutil
from pathlib import Path

def test_chrome_installation():
    """Test if Chrome is installed"""
    print("=" * 50)
    print("TESTING CHROME INSTALLATION")
    print("=" * 50)
    
    # Check if chrome executable exists
    chrome_paths = [
        "chrome",
        "google-chrome", 
        "google-chrome-stable",
        "chromium",
        "chromium-browser"
    ]
    
    found_chrome = False
    for chrome_path in chrome_paths:
        if shutil.which(chrome_path):
            print(f"✅ Found Chrome at: {chrome_path}")
            found_chrome = True
        else:
            print(f"❌ Not found: {chrome_path}")
    
    # Check Windows-specific paths
    if os.name == 'nt':  # Windows
        print("\nChecking Windows-specific Chrome paths:")
        windows_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
        ]
        
        for path in windows_paths:
            if os.path.exists(path):
                print(f"✅ Found Chrome at: {path}")
                found_chrome = True
            else:
                print(f"❌ Not found: {path}")
    
    if not found_chrome:
        print("\n❌ Chrome not found! Please install Google Chrome.")
        return False
    else:
        print("\n✅ Chrome installation found!")
        return True

def test_python_packages():
    """Test if required Python packages are installed"""
    print("\n" + "=" * 50)
    print("TESTING PYTHON PACKAGES")
    print("=" * 50)
    
    required_packages = [
        'selenium',
        'webdriver-manager',
        'requests',
        'beautifulsoup4',
        'lxml'
    ]
    
    all_installed = True
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package} is installed")
        except ImportError:
            print(f"❌ {package} is NOT installed")
            all_installed = False
    
    if not all_installed:
        print("\n❌ Some packages are missing. Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All required packages are installed!")
        return True

def test_webdriver_manager():
    """Test WebDriver Manager functionality"""
    print("\n" + "=" * 50)
    print("TESTING WEBDRIVER MANAGER")
    print("=" * 50)
    
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.chrome.options import Options
        
        print("✅ WebDriver Manager imports successful")
        
        # Try to get ChromeDriver path
        try:
            driver_path = ChromeDriverManager().install()
            print(f"✅ ChromeDriver path: {driver_path}")
            
            # Check if the driver file exists
            if os.path.exists(driver_path):
                print("✅ ChromeDriver file exists")
            else:
                print("❌ ChromeDriver file not found")
                return False
                
        except Exception as e:
            print(f"❌ Failed to install ChromeDriver: {str(e)}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ WebDriver Manager test failed: {str(e)}")
        return False

def test_selenium_webdriver():
    """Test Selenium WebDriver creation"""
    print("\n" + "=" * 50)
    print("TESTING SELENIUM WEBDRIVER")
    print("=" * 50)
    
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.chrome.options import Options
        
        # Create Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        
        # Create service
        service = Service(ChromeDriverManager().install())
        
        # Try to create WebDriver
        print("Creating WebDriver instance...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Test basic functionality
        print("Testing basic WebDriver functionality...")
        driver.get("about:blank")
        title = driver.title
        print(f"✅ WebDriver working! Page title: {title}")
        
        # Close driver
        driver.quit()
        print("✅ WebDriver closed successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Selenium WebDriver test failed: {str(e)}")
        return False

def test_network_connectivity():
    """Test network connectivity for ChromeDriver download"""
    print("\n" + "=" * 50)
    print("TESTING NETWORK CONNECTIVITY")
    print("=" * 50)
    
    try:
        import requests
        
        # Test connection to ChromeDriver download URL
        test_urls = [
            "https://chromedriver.storage.googleapis.com",
            "https://google.com",
            "https://github.com"
        ]
        
        for url in test_urls:
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    print(f"✅ {url} - OK")
                else:
                    print(f"⚠️ {url} - Status: {response.status_code}")
            except Exception as e:
                print(f"❌ {url} - Error: {str(e)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Network test failed: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("AUTO FORM FILLER - BROWSER SETUP DIAGNOSTIC")
    print("=" * 60)
    
    tests = [
        ("Chrome Installation", test_chrome_installation),
        ("Python Packages", test_python_packages),
        ("Network Connectivity", test_network_connectivity),
        ("WebDriver Manager", test_webdriver_manager),
        ("Selenium WebDriver", test_selenium_webdriver)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test crashed: {str(e)}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("DIAGNOSTIC SUMMARY")
    print("=" * 60)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nPassed: {passed}/{len(results)} tests")
    
    if passed == len(results):
        print("\n🎉 All tests passed! Your browser setup should work.")
    else:
        print("\n⚠️ Some tests failed. Please fix the issues above.")
        print("\nQUICK FIXES:")
        print("1. Install Chrome: https://www.google.com/chrome/")
        print("2. Update packages: pip install --upgrade -r requirements.txt")
        print("3. Check internet connection")
        print("4. Try running as administrator")

if __name__ == "__main__":
    main()
