"""
AI Agents integration for generating form answers
"""
import openai
import google.generativeai as genai
from typing import Optional, Dict, Any
import logging
from config import Config

logger = logging.getLogger(__name__)

class AIAgent:
    """Base class for AI agents"""
    
    def __init__(self):
        self.config = Config()
    
    def generate_answer(self, question: str, context: str = "") -> str:
        """Generate an answer for a given question"""
        raise NotImplementedError

class OpenAIAgent(AIAgent):
    """OpenAI ChatGPT integration"""
    
    def __init__(self):
        super().__init__()
        if not self.config.OPENAI_API_KEY:
            raise ValueError("OpenAI API key not found. Please set OPENAI_API_KEY in your environment.")
        
        openai.api_key = self.config.OPENAI_API_KEY
        self.model = self.config.AI_MODEL_OPENAI
    
    def generate_answer(self, question: str, context: str = "") -> str:
        """Generate answer using OpenAI GPT"""
        try:
            prompt = self._build_prompt(question, context)
            
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that provides concise, appropriate answers for form questions."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150,
                temperature=0.7
            )
            
            answer = response.choices[0].message.content.strip()
            logger.info(f"Generated answer for question: {question[:50]}...")
            return answer
            
        except Exception as e:
            logger.error(f"Error generating answer with OpenAI: {str(e)}")
            return "Unable to generate answer"

    def _build_prompt(self, question: str, context: str) -> str:
        """Build the prompt for the AI"""
        prompt = f"Question: {question}"
        if context:
            prompt += f"\nContext: {context}"
        prompt += "\n\nPlease provide a concise, appropriate answer for this form question:"
        return prompt

class GeminiAgent(AIAgent):
    """Google Gemini integration"""
    
    def __init__(self):
        super().__init__()
        if not self.config.GEMINI_API_KEY:
            raise ValueError("Gemini API key not found. Please set GEMINI_API_KEY in your environment.")
        
        genai.configure(api_key=self.config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(self.config.AI_MODEL_GEMINI)
    
    def generate_answer(self, question: str, context: str = "") -> str:
        """Generate answer using Google Gemini"""
        try:
            prompt = self._build_prompt(question, context)
            
            response = self.model.generate_content(prompt)
            answer = response.text.strip()
            
            logger.info(f"Generated answer for question: {question[:50]}...")
            return answer
            
        except Exception as e:
            logger.error(f"Error generating answer with Gemini: {str(e)}")
            return "Unable to generate answer"

    def _build_prompt(self, question: str, context: str) -> str:
        """Build the prompt for the AI"""
        prompt = f"Question: {question}"
        if context:
            prompt += f"\nContext: {context}"
        prompt += "\n\nPlease provide a concise, appropriate answer for this form question:"
        return prompt

class AIAgentManager:
    """Manager class for handling different AI agents"""
    
    def __init__(self):
        self.config = Config()
        self.agents = {}
        self._initialize_agents()
    
    def _initialize_agents(self):
        """Initialize available AI agents"""
        try:
            if self.config.OPENAI_API_KEY:
                self.agents['openai'] = OpenAIAgent()
                logger.info("OpenAI agent initialized")
        except Exception as e:
            logger.warning(f"Failed to initialize OpenAI agent: {str(e)}")
        
        try:
            if self.config.GEMINI_API_KEY:
                self.agents['gemini'] = GeminiAgent()
                logger.info("Gemini agent initialized")
        except Exception as e:
            logger.warning(f"Failed to initialize Gemini agent: {str(e)}")
    
    def get_answer(self, question: str, context: str = "", provider: str = None) -> str:
        """Get answer from specified AI provider or default"""
        if not provider:
            provider = self.config.DEFAULT_AI_PROVIDER
        
        if provider not in self.agents:
            available = list(self.agents.keys())
            if available:
                provider = available[0]
                logger.warning(f"Requested provider not available, using {provider}")
            else:
                logger.error("No AI agents available")
                return "No AI agents available"
        
        return self.agents[provider].generate_answer(question, context)
    
    def get_available_providers(self) -> list:
        """Get list of available AI providers"""
        return list(self.agents.keys())
