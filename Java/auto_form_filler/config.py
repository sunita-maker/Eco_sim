"""
Configuration settings for the Auto Google Form Filler
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # AI API Keys
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    
    # Browser settings
    HEADLESS_MODE = os.getenv('HEADLESS_MODE', 'False').lower() == 'true'
    BROWSER_WAIT_TIMEOUT = int(os.getenv('BROWSER_WAIT_TIMEOUT', '10'))
    
    # AI Settings
    DEFAULT_AI_PROVIDER = os.getenv('DEFAULT_AI_PROVIDER', 'openai')  # 'openai' or 'gemini'
    AI_MODEL_OPENAI = os.getenv('AI_MODEL_OPENAI', 'gpt-3.5-turbo')
    AI_MODEL_GEMINI = os.getenv('AI_MODEL_GEMINI', 'gemini-pro')
    
    # Form settings
    MAX_RETRIES = int(os.getenv('MAX_RETRIES', '3'))
    RETRY_DELAY = int(os.getenv('RETRY_DELAY', '2'))
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'form_filler.log')
