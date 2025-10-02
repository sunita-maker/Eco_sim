"""
Simple GUI interface for the Auto Google Form Filler
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import threading
from typing import Dict, Any
import logging

from main import AutoFormFiller

logger = logging.getLogger(__name__)

class FormFillerGUI:
    """GUI interface for the form filler"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Auto Google Form Filler")
        self.root.geometry("600x500")
        
        self.app = None
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # URL input
        ttk.Label(main_frame, text="Google Form URL:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.url_var = tk.StringVar()
        url_entry = ttk.Entry(main_frame, textvariable=self.url_var, width=60)
        url_entry.grid(row=0, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Options frame
        options_frame = ttk.LabelFrame(main_frame, text="Options", padding="5")
        options_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # Use AI checkbox
        self.use_ai_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Use AI for answers", variable=self.use_ai_var).grid(row=0, column=0, sticky=tk.W, pady=2)
        
        # Submit form checkbox
        self.submit_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(options_frame, text="Submit form after filling", variable=self.submit_var).grid(row=0, column=1, sticky=tk.W, pady=2)
        
        # Headless mode checkbox
        self.headless_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(options_frame, text="Headless mode", variable=self.headless_var).grid(row=1, column=0, sticky=tk.W, pady=2)
        
        # Custom answers frame
        custom_frame = ttk.LabelFrame(main_frame, text="Custom Answers (Optional)", padding="5")
        custom_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # Load custom answers button
        ttk.Button(custom_frame, text="Load Custom Answers", command=self.load_custom_answers).grid(row=0, column=0, pady=5)
        
        # Custom answers display
        self.custom_answers_text = tk.Text(custom_frame, height=6, width=70)
        self.custom_answers_text.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Scrollbar for custom answers
        scrollbar = ttk.Scrollbar(custom_frame, orient="vertical", command=self.custom_answers_text.yview)
        scrollbar.grid(row=1, column=2, sticky=(tk.N, tk.S))
        self.custom_answers_text.configure(yscrollcommand=scrollbar.set)
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=3, pady=20)
        
        self.fill_button = ttk.Button(button_frame, text="Fill Form", command=self.fill_form_threaded)
        self.fill_button.grid(row=0, column=0, padx=5)
        
        ttk.Button(button_frame, text="Clear", command=self.clear_form).grid(row=0, column=1, padx=5)
        ttk.Button(button_frame, text="Exit", command=self.root.quit).grid(row=0, column=2, padx=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # Status label
        self.status_var = tk.StringVar(value="Ready")
        status_label = ttk.Label(main_frame, textvariable=self.status_var)
        status_label.grid(row=5, column=0, columnspan=3, pady=5)
        
        # Results text area
        results_frame = ttk.LabelFrame(main_frame, text="Results", padding="5")
        results_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        self.results_text = tk.Text(results_frame, height=8, width=70)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar for results
        results_scrollbar = ttk.Scrollbar(results_frame, orient="vertical", command=self.results_text.yview)
        results_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.results_text.configure(yscrollcommand=results_scrollbar.set)
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(6, weight=1)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
    
    def load_custom_answers(self):
        """Load custom answers from JSON file"""
        file_path = filedialog.askopenfilename(
            title="Select Custom Answers File",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r') as f:
                    custom_answers = json.load(f)
                
                # Display in text area
                self.custom_answers_text.delete(1.0, tk.END)
                self.custom_answers_text.insert(1.0, json.dumps(custom_answers, indent=2))
                
                messagebox.showinfo("Success", "Custom answers loaded successfully")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load custom answers: {str(e)}")
    
    def get_custom_answers(self) -> Dict[str, str]:
        """Get custom answers from text area"""
        try:
            text = self.custom_answers_text.get(1.0, tk.END).strip()
            if text:
                return json.loads(text)
        except Exception as e:
            logger.error(f"Error parsing custom answers: {str(e)}")
        return {}
    
    def fill_form_threaded(self):
        """Fill form in a separate thread to prevent GUI freezing"""
        self.fill_button.config(state='disabled')
        self.progress.start()
        self.status_var.set("Initializing...")
        
        thread = threading.Thread(target=self.fill_form)
        thread.daemon = True
        thread.start()
    
    def fill_form(self):
        """Fill the form"""
        try:
            url = self.url_var.get().strip()
            if not url:
                self.update_status("Please enter a Google Form URL")
                return
            
            # Update status
            self.update_status("Setting up browser...")
            
            # Initialize app
            self.app = AutoFormFiller()
            
            # Update config for headless mode
            if self.headless_var.get():
                self.app.config.HEADLESS_MODE = True
            
            # Setup browser
            if not self.app.setup_browser():
                self.update_status("Failed to setup browser")
                return
            
            # Setup AI manager
            self.app.setup_ai_manager()
            
            # Get custom answers
            custom_answers = self.get_custom_answers()
            
            # Update status
            self.update_status("Filling form...")
            
            # Fill the form
            success = self.app.fill_form(
                url=url,
                custom_answers=custom_answers if custom_answers else None,
                use_ai=self.use_ai_var.get(),
                submit=self.submit_var.get()
            )
            
            if success:
                self.update_status("Form filled successfully!")
                
                # Display results
                summary = self.app.get_form_summary()
                if summary:
                    self.display_results(summary)
            else:
                self.update_status("Failed to fill form")
        
        except Exception as e:
            logger.error(f"Error in fill_form: {str(e)}")
            self.update_status(f"Error: {str(e)}")
        
        finally:
            self.progress.stop()
            self.fill_button.config(state='normal')
            if self.app:
                self.app.close()
    
    def update_status(self, message: str):
        """Update status label"""
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def display_results(self, summary: Dict[str, Any]):
        """Display form filling results"""
        self.results_text.delete(1.0, tk.END)
        
        results = f"Form Filling Results:\n"
        results += f"Total fields filled: {summary['total_fields']}\n\n"
        
        for i, field in enumerate(summary['filled_fields'], 1):
            results += f"{i}. {field['question'][:60]}...\n"
            results += f"   Answer: {field['answer'][:50]}...\n"
            results += f"   Type: {field['type']}\n\n"
        
        self.results_text.insert(1.0, results)
    
    def clear_form(self):
        """Clear all form inputs"""
        self.url_var.set("")
        self.custom_answers_text.delete(1.0, tk.END)
        self.results_text.delete(1.0, tk.END)
        self.status_var.set("Ready")

def main():
    """Main function for GUI"""
    root = tk.Tk()
    app = FormFillerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
