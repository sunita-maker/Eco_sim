"""
Auto Google Form Filler - Main Application
"""
import logging
import sys
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from typing import Dict, Any, Optional
import json

from config import Config
from form_filler import FormFiller
from ai_agents import AIAgentManager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('form_filler.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

class AutoFormFiller:
    """Main application class for auto form filling"""
    
    def __init__(self):
        self.config = Config()
        self.driver = None
        self.ai_manager = None
        self.form_filler = None
    
    def setup_browser(self) -> bool:
        """Setup Chrome browser with appropriate options"""
        try:
            logger.info("Setting up Chrome browser...")
            
            # Check if Chrome is installed
            if not self._check_chrome_installation():
                logger.error("Chrome browser not found. Please install Google Chrome.")
                return False
            
            chrome_options = Options()
            
            if self.config.HEADLESS_MODE:
                chrome_options.add_argument("--headless")
                logger.info("Running in headless mode")
            
            # Essential Chrome options for stability
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--disable-web-security")
            chrome_options.add_argument("--disable-features=VizDisplayCompositor")
            chrome_options.add_argument("--window-size=1920,1080")
            chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
            
            # Try to setup Chrome driver
            logger.info("Installing/updating ChromeDriver...")
            try:
                service = Service(ChromeDriverManager().install())
                logger.info("ChromeDriver installed successfully")
            except Exception as e:
                logger.error(f"Failed to install ChromeDriver: {str(e)}")
                return False
            
            # Create WebDriver instance
            logger.info("Creating WebDriver instance...")
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # Test the driver
            self.driver.get("about:blank")
            logger.info("Browser setup completed successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error setting up browser: {str(e)}")
            self._print_troubleshooting_tips()
            return False
    
    def _check_chrome_installation(self) -> bool:
        """Check if Chrome is installed on the system"""
        import subprocess
        import shutil
        
        # Check if chrome executable exists
        chrome_paths = [
            "chrome",
            "google-chrome",
            "google-chrome-stable",
            "chromium",
            "chromium-browser"
        ]
        
        for chrome_path in chrome_paths:
            if shutil.which(chrome_path):
                logger.info(f"Found Chrome at: {chrome_path}")
                return True
        
        # Try to find Chrome in common Windows locations
        import os
        windows_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
        ]
        
        for path in windows_paths:
            if os.path.exists(path):
                logger.info(f"Found Chrome at: {path}")
                return True
        
        return False
    
    def _print_troubleshooting_tips(self):
        """Print troubleshooting tips for browser setup issues"""
        print("\n" + "="*60)
        print("BROWSER SETUP TROUBLESHOOTING TIPS")
        print("="*60)
        print("1. Make sure Google Chrome is installed on your system")
        print("2. Try updating Chrome to the latest version")
        print("3. Check your internet connection (needed for ChromeDriver download)")
        print("4. Try running as administrator")
        print("5. Disable antivirus temporarily (it might block ChromeDriver)")
        print("6. Check if Chrome is running in the background and close it")
        print("7. Try running: pip install --upgrade webdriver-manager selenium")
        print("8. For Windows, try: pip install --upgrade webdriver-manager[windows]")
        print("="*60)
    
    def setup_ai_manager(self) -> bool:
        """Setup AI manager for answer generation"""
        try:
            self.ai_manager = AIAgentManager()
            available_providers = self.ai_manager.get_available_providers()
            
            if available_providers:
                logger.info(f"AI providers available: {', '.join(available_providers)}")
                return True
            else:
                logger.warning("No AI providers available. Form filling will use default answers.")
                return True
                
        except Exception as e:
            logger.error(f"Error setting up AI manager: {str(e)}")
            return False
    
    def fill_form(self, url: str, custom_answers: Dict[str, str] = None, use_ai: bool = True, submit: bool = False) -> bool:
        """Fill a Google Form with the given URL"""
        try:
            if not self.driver:
                logger.error("Browser not initialized")
                return False
            
            # Initialize form filler
            self.form_filler = FormFiller(self.driver, self.ai_manager)
            
            # Fill the form
            success = self.form_filler.fill_form(url, custom_answers, use_ai)
            
            if success and submit:
                submit_success = self.form_filler.submit_form()
                if submit_success:
                    logger.info("Form filled and submitted successfully")
                else:
                    logger.warning("Form filled but submission failed")
            
            return success
            
        except Exception as e:
            logger.error(f"Error filling form: {str(e)}")
            return False
    
    def get_form_summary(self) -> Optional[Dict[str, Any]]:
        """Get summary of the last filled form"""
        if self.form_filler:
            return {
                'filled_fields': self.form_filler.get_filled_fields_summary(),
                'total_fields': len(self.form_filler.get_filled_fields_summary())
            }
        return None
    
    def close(self):
        """Close the browser and cleanup"""
        if self.driver:
            self.driver.quit()
            logger.info("Browser closed")

def main():
    """Main function for command line usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Auto Google Form Filler')
    parser.add_argument('url', help='Google Form URL')
    parser.add_argument('--custom-answers', help='JSON file with custom answers')
    parser.add_argument('--no-ai', action='store_true', help='Disable AI answer generation')
    parser.add_argument('--submit', action='store_true', help='Submit the form after filling')
    parser.add_argument('--headless', action='store_true', help='Run in headless mode')
    
    args = parser.parse_args()
    
    # Update config if headless mode is specified
    if args.headless:
        Config.HEADLESS_MODE = True
    
    # Load custom answers if provided
    custom_answers = None
    if args.custom_answers:
        try:
            with open(args.custom_answers, 'r') as f:
                custom_answers = json.load(f)
        except Exception as e:
            logger.error(f"Error loading custom answers: {str(e)}")
            return
    
    # Initialize and run the form filler
    app = AutoFormFiller()
    
    try:
        # Setup browser
        if not app.setup_browser():
            logger.error("Failed to setup browser")
            return
        
        # Setup AI manager
        app.setup_ai_manager()
        
        # Fill the form
        success = app.fill_form(
            url=args.url,
            custom_answers=custom_answers,
            use_ai=not args.no_ai,
            submit=args.submit
        )
        
        if success:
            logger.info("Form filling completed successfully")
            
            # Print summary
            summary = app.get_form_summary()
            if summary:
                print(f"\nForm Summary:")
                print(f"Total fields filled: {summary['total_fields']}")
                for field in summary['filled_fields']:
                    print(f"- {field['question'][:50]}... -> {field['answer'][:30]}...")
        else:
            logger.error("Form filling failed")
    
    finally:
        app.close()

if __name__ == "__main__":
    main()
