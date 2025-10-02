"""
Form filling automation using Selenium WebDriver
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementNotInteractableException
import logging
import time
from typing import List, Dict, Any, Optional
from form_parser import FormField, GoogleFormParser
from ai_agents import AIAgentManager

logger = logging.getLogger(__name__)

class FormFiller:
    """Handles automatic form filling"""
    
    def __init__(self, driver: webdriver.Chrome, ai_manager: AIAgentManager = None):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.parser = GoogleFormParser(driver)
        self.ai_manager = ai_manager or AIAgentManager()
        self.filled_fields = []
    
    def fill_form(self, url: str, custom_answers: Dict[str, str] = None, use_ai: bool = True) -> bool:
        """Fill a Google Form automatically"""
        try:
            # Detect if it's a Google Form
            if not self.parser.detect_google_form(url):
                logger.error("URL is not a Google Form")
                return False
            
            # Parse form fields
            fields = self.parser.parse_form_fields()
            if not fields:
                logger.error("No form fields found")
                return False
            
            logger.info(f"Found {len(fields)} form fields")
            
            # Fill each field
            for field in fields:
                self._fill_field(field, custom_answers, use_ai)
                time.sleep(0.5)  # Small delay between fields
            
            logger.info(f"Successfully filled {len(self.filled_fields)} fields")
            return True
            
        except Exception as e:
            logger.error(f"Error filling form: {str(e)}")
            return False
    
    def _fill_field(self, field: FormField, custom_answers: Dict[str, str] = None, use_ai: bool = True):
        """Fill a single form field"""
        try:
            # Check for custom answer first
            if custom_answers and field.question in custom_answers:
                answer = custom_answers[field.question]
                logger.info(f"Using custom answer for: {field.question[:50]}...")
            elif use_ai and self.ai_manager:
                answer = self._get_ai_answer(field)
            else:
                answer = self._get_default_answer(field)
            
            # Fill the field based on its type
            success = self._fill_field_by_type(field, answer)
            
            if success:
                self.filled_fields.append({
                    'question': field.question,
                    'answer': answer,
                    'type': field.field_type
                })
                logger.info(f"Filled field: {field.question[:50]}...")
            else:
                logger.warning(f"Failed to fill field: {field.question[:50]}...")
                
        except Exception as e:
            logger.error(f"Error filling field '{field.question}': {str(e)}")
    
    def _get_ai_answer(self, field: FormField) -> str:
        """Get answer from AI agent"""
        try:
            context = f"Field type: {field.field_type}"
            if field.options:
                context += f", Options: {', '.join(field.options[:5])}"
            
            answer = self.ai_manager.get_answer(field.question, context)
            
            # Validate answer against field type and options
            answer = self._validate_answer(answer, field)
            
            return answer
            
        except Exception as e:
            logger.error(f"Error getting AI answer: {str(e)}")
            return self._get_default_answer(field)
    
    def _get_default_answer(self, field: FormField) -> str:
        """Get default answer based on field type"""
        if field.field_type == 'text':
            return "Sample text answer"
        elif field.field_type == 'textarea':
            return "This is a sample text area response."
        elif field.field_type in ['radio', 'dropdown']:
            return field.options[0] if field.options else "Option 1"
        elif field.field_type == 'checkbox':
            return field.options[0] if field.options else "Option 1"
        else:
            return "Sample answer"
    
    def _validate_answer(self, answer: str, field: FormField) -> str:
        """Validate and adjust answer based on field constraints"""
        if field.field_type in ['radio', 'dropdown'] and field.options:
            # Check if answer matches any option
            for option in field.options:
                if answer.lower() in option.lower() or option.lower() in answer.lower():
                    return option
            # If no match, return first option
            return field.options[0]
        
        return answer
    
    def _fill_field_by_type(self, field: FormField, answer: str) -> bool:
        """Fill field based on its type"""
        try:
            if field.field_type == 'text':
                return self._fill_text_field(field, answer)
            elif field.field_type == 'textarea':
                return self._fill_textarea_field(field, answer)
            elif field.field_type == 'radio':
                return self._fill_radio_field(field, answer)
            elif field.field_type == 'checkbox':
                return self._fill_checkbox_field(field, answer)
            elif field.field_type == 'dropdown':
                return self._fill_dropdown_field(field, answer)
            else:
                logger.warning(f"Unknown field type: {field.field_type}")
                return False
                
        except Exception as e:
            logger.error(f"Error filling {field.field_type} field: {str(e)}")
            return False
    
    def _fill_text_field(self, field: FormField, answer: str) -> bool:
        """Fill text input field"""
        try:
            element = self.driver.find_element(By.CSS_SELECTOR, f"input[type='text'], input[type='email'], input[type='number']")
            element.clear()
            element.send_keys(answer)
            return True
        except NoSuchElementException:
            return False
    
    def _fill_textarea_field(self, field: FormField, answer: str) -> bool:
        """Fill textarea field"""
        try:
            element = self.driver.find_element(By.CSS_SELECTOR, "textarea")
            element.clear()
            element.send_keys(answer)
            return True
        except NoSuchElementException:
            return False
    
    def _fill_radio_field(self, field: FormField, answer: str) -> bool:
        """Fill radio button field"""
        try:
            # Find radio button that matches the answer
            radio_buttons = self.driver.find_elements(By.CSS_SELECTOR, "input[type='radio']")
            for radio in radio_buttons:
                try:
                    # Get the label text
                    label = radio.find_element(By.XPATH, "following-sibling::*[1]")
                    if answer.lower() in label.text.lower() or label.text.lower() in answer.lower():
                        radio.click()
                        return True
                except:
                    continue
            return False
        except NoSuchElementException:
            return False
    
    def _fill_checkbox_field(self, field: FormField, answer: str) -> bool:
        """Fill checkbox field"""
        try:
            # Find checkbox that matches the answer
            checkboxes = self.driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
            for checkbox in checkboxes:
                try:
                    # Get the label text
                    label = checkbox.find_element(By.XPATH, "following-sibling::*[1]")
                    if answer.lower() in label.text.lower() or label.text.lower() in answer.lower():
                        checkbox.click()
                        return True
                except:
                    continue
            return False
        except NoSuchElementException:
            return False
    
    def _fill_dropdown_field(self, field: FormField, answer: str) -> bool:
        """Fill dropdown field"""
        try:
            # Try different dropdown selectors
            selectors = [
                "select",
                "div[role='listbox']",
                "div[role='combobox']"
            ]
            
            for selector in selectors:
                try:
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if element.tag_name == 'select':
                        select = Select(element)
                        select.select_by_visible_text(answer)
                        return True
                    else:
                        # Click to open dropdown
                        element.click()
                        time.sleep(0.5)
                        
                        # Find and click the option
                        options = self.driver.find_elements(By.CSS_SELECTOR, "div[role='option']")
                        for option in options:
                            if answer.lower() in option.text.lower() or option.text.lower() in answer.lower():
                                option.click()
                                return True
                        return False
                except:
                    continue
            
            return False
        except NoSuchElementException:
            return False
    
    def submit_form(self) -> bool:
        """Submit the form"""
        try:
            # Look for submit button
            submit_selectors = [
                "button[type='submit']",
                "input[type='submit']",
                "div[role='button']",
                "span[role='button']"
            ]
            
            for selector in submit_selectors:
                try:
                    submit_btn = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if "submit" in submit_btn.text.lower() or "send" in submit_btn.text.lower():
                        submit_btn.click()
                        logger.info("Form submitted successfully")
                        return True
                except:
                    continue
            
            logger.warning("Submit button not found")
            return False
            
        except Exception as e:
            logger.error(f"Error submitting form: {str(e)}")
            return False
    
    def get_filled_fields_summary(self) -> List[Dict[str, Any]]:
        """Get summary of filled fields"""
        return self.filled_fields.copy()
