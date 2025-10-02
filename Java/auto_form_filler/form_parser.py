"""
Google Form detection and parsing functionality
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from bs4 import BeautifulSoup
import logging
from typing import List, Dict, Any, Optional
import re

logger = logging.getLogger(__name__)

class FormField:
    """Represents a form field"""
    
    def __init__(self, field_type: str, question: str, element, options: List[str] = None):
        self.field_type = field_type  # 'text', 'radio', 'checkbox', 'dropdown', 'textarea'
        self.question = question
        self.element = element
        self.options = options or []
        self.required = False
    
    def __str__(self):
        return f"FormField(type={self.field_type}, question='{self.question[:50]}...', options={len(self.options)})"

class GoogleFormParser:
    """Parser for Google Forms"""
    
    def __init__(self, driver: webdriver.Chrome):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def detect_google_form(self, url: str) -> bool:
        """Check if the URL is a Google Form"""
        try:
            self.driver.get(url)
            # Check for Google Forms indicators
            indicators = [
                "docs.google.com/forms",
                "form.google.com",
                "forms.gle"
            ]
            
            current_url = self.driver.current_url
            return any(indicator in current_url for indicator in indicators)
            
        except Exception as e:
            logger.error(f"Error detecting Google Form: {str(e)}")
            return False
    
    def parse_form_fields(self) -> List[FormField]:
        """Parse all form fields from the current page"""
        fields = []
        
        try:
            # Wait for form to load
            self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[role='main']")))
            
            # Get page source and parse with BeautifulSoup
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            
            # Find all form sections
            form_sections = soup.find_all('div', {'role': 'group'})
            
            for section in form_sections:
                field = self._parse_form_section(section)
                if field:
                    fields.append(field)
            
            logger.info(f"Parsed {len(fields)} form fields")
            return fields
            
        except TimeoutException:
            logger.error("Timeout waiting for form to load")
            return []
        except Exception as e:
            logger.error(f"Error parsing form fields: {str(e)}")
            return []
    
    def _parse_form_section(self, section) -> Optional[FormField]:
        """Parse a single form section"""
        try:
            # Extract question text
            question_elem = section.find('div', {'role': 'heading'}) or section.find('span', {'role': 'heading'})
            if not question_elem:
                return None
            
            question = question_elem.get_text(strip=True)
            
            # Determine field type and options
            field_type, options = self._determine_field_type(section)
            
            if not field_type:
                return None
            
            # Find the actual form element
            element = self._find_form_element(section, field_type)
            
            if element:
                field = FormField(field_type, question, element, options)
                field.required = self._is_required(section)
                return field
            
        except Exception as e:
            logger.error(f"Error parsing form section: {str(e)}")
        
        return None
    
    def _determine_field_type(self, section) -> tuple:
        """Determine the field type and extract options"""
        field_type = None
        options = []
        
        # Check for text input
        if section.find('input', {'type': 'text'}) or section.find('input', {'type': 'email'}) or section.find('input', {'type': 'number'}):
            field_type = 'text'
        
        # Check for textarea
        elif section.find('textarea'):
            field_type = 'textarea'
        
        # Check for radio buttons
        elif section.find('input', {'type': 'radio'}):
            field_type = 'radio'
            options = self._extract_radio_options(section)
        
        # Check for checkboxes
        elif section.find('input', {'type': 'checkbox'}):
            field_type = 'checkbox'
            options = self._extract_checkbox_options(section)
        
        # Check for dropdown
        elif section.find('select') or section.find('div', {'role': 'listbox'}):
            field_type = 'dropdown'
            options = self._extract_dropdown_options(section)
        
        return field_type, options
    
    def _extract_radio_options(self, section) -> List[str]:
        """Extract radio button options"""
        options = []
        radio_inputs = section.find_all('input', {'type': 'radio'})
        for radio in radio_inputs:
            label = radio.find_next('span') or radio.find_next('label')
            if label:
                options.append(label.get_text(strip=True))
        return options
    
    def _extract_checkbox_options(self, section) -> List[str]:
        """Extract checkbox options"""
        options = []
        checkbox_inputs = section.find_all('input', {'type': 'checkbox'})
        for checkbox in checkbox_inputs:
            label = checkbox.find_next('span') or checkbox.find_next('label')
            if label:
                options.append(label.get_text(strip=True))
        return options
    
    def _extract_dropdown_options(self, section) -> List[str]:
        """Extract dropdown options"""
        options = []
        # Try different dropdown selectors
        selectors = [
            'select option',
            'div[role="option"]',
            'li[role="option"]'
        ]
        
        for selector in selectors:
            option_elements = section.select(selector)
            for option in option_elements:
                text = option.get_text(strip=True)
                if text and text not in options:
                    options.append(text)
        
        return options
    
    def _find_form_element(self, section, field_type: str):
        """Find the actual form element for interaction"""
        try:
            if field_type == 'text':
                return section.find('input', {'type': 'text'}) or section.find('input', {'type': 'email'}) or section.find('input', {'type': 'number'})
            elif field_type == 'textarea':
                return section.find('textarea')
            elif field_type in ['radio', 'checkbox']:
                return section.find('input', {'type': field_type})
            elif field_type == 'dropdown':
                return section.find('select') or section.find('div', {'role': 'listbox'})
        except Exception as e:
            logger.error(f"Error finding form element: {str(e)}")
        
        return None
    
    def _is_required(self, section) -> bool:
        """Check if the field is required"""
        # Look for required indicators
        required_indicators = ['*', 'required', 'mandatory']
        section_text = section.get_text().lower()
        return any(indicator in section_text for indicator in required_indicators)
    
    def get_form_title(self) -> str:
        """Get the form title"""
        try:
            title_elem = self.driver.find_element(By.CSS_SELECTOR, 'h1, .freebirdFormviewerViewHeaderTitle')
            return title_elem.text.strip()
        except NoSuchElementException:
            return "Untitled Form"
