"""
Example usage of the Auto Google Form Filler
"""
import json
from main import AutoFormFiller

def example_basic_usage():
    """Basic example of filling a form with AI"""
    app = AutoFormFiller()
    
    try:
        # Setup browser
        if not app.setup_browser():
            print("Failed to setup browser")
            return
        
        # Setup AI manager
        app.setup_ai_manager()
        
        # Fill form with AI
        url = "https://forms.gle/your-form-url-here"
        success = app.fill_form(url, use_ai=True, submit=False)
        
        if success:
            print("Form filled successfully!")
            summary = app.get_form_summary()
            print(f"Filled {summary['total_fields']} fields")
        else:
            print("Failed to fill form")
    
    finally:
        app.close()

def example_with_custom_answers():
    """Example using custom answers"""
    app = AutoFormFiller()
    
    try:
        # Setup browser
        if not app.setup_browser():
            print("Failed to setup browser")
            return
        
        # Setup AI manager
        app.setup_ai_manager()
        
        # Load custom answers
        with open('sample_answers.json', 'r') as f:
            custom_answers = json.load(f)
        
        # Fill form with custom answers
        url = "https://forms.gle/your-form-url-here"
        success = app.fill_form(url, custom_answers=custom_answers, use_ai=False, submit=True)
        
        if success:
            print("Form filled and submitted successfully!")
        else:
            print("Failed to fill form")
    
    finally:
        app.close()

def example_mixed_answers():
    """Example using both custom answers and AI"""
    app = AutoFormFiller()
    
    try:
        # Setup browser
        if not app.setup_browser():
            print("Failed to setup browser")
            return
        
        # Setup AI manager
        app.setup_ai_manager()
        
        # Mix of custom and AI answers
        custom_answers = {
            "What is your name?": "Jane Smith",
            "What is your email?": "jane.smith@example.com"
        }
        
        # Fill form (custom answers will be used where available, AI for others)
        url = "https://forms.gle/your-form-url-here"
        success = app.fill_form(url, custom_answers=custom_answers, use_ai=True, submit=False)
        
        if success:
            print("Form filled successfully!")
            summary = app.get_form_summary()
            
            print("\nFilled fields:")
            for field in summary['filled_fields']:
                print(f"- {field['question'][:50]}... -> {field['answer'][:30]}...")
        else:
            print("Failed to fill form")
    
    finally:
        app.close()

if __name__ == "__main__":
    print("Auto Google Form Filler - Examples")
    print("==================================")
    print()
    print("1. Basic usage with AI")
    print("2. Custom answers only")
    print("3. Mixed custom and AI answers")
    print()
    
    choice = input("Select example (1-3): ").strip()
    
    if choice == "1":
        example_basic_usage()
    elif choice == "2":
        example_with_custom_answers()
    elif choice == "3":
        example_mixed_answers()
    else:
        print("Invalid choice")

