# Auto Google Form Filler

An intelligent automation tool that can automatically fill Google Forms using AI-powered answer generation from ChatGPT and Gemini, or custom answers.

## Features

- 🤖 **AI-Powered Answers**: Generate intelligent responses using OpenAI ChatGPT or Google Gemini
- 📝 **Custom Answers**: Provide your own answers for specific questions
- 🔍 **Smart Form Detection**: Automatically detects and parses Google Form fields
- 🎯 **Multiple Field Types**: Supports text, radio buttons, checkboxes, dropdowns, and textareas
- 🖥️ **GUI Interface**: Easy-to-use graphical interface
- ⌨️ **Command Line**: Command-line interface for automation
- 🔒 **Safe & Secure**: No data collection, runs locally on your machine

## Installation

### Prerequisites

- Python 3.7 or higher
- Chrome browser installed
- API keys for AI services (optional but recommended)

### Setup

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd auto_form_filler
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   - Copy `env_example.txt` to `.env`
   - Add your API keys:
     ```
     OPENAI_API_KEY=your_openai_api_key_here
     GEMINI_API_KEY=your_gemini_api_key_here
     ```

4. **Get API Keys** (Optional but recommended)
   - **OpenAI**: Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
   - **Gemini**: Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

## Usage

### GUI Mode (Recommended for beginners)

Run the graphical interface:
```bash
python gui.py
```

1. Enter the Google Form URL
2. Choose your options (AI answers, submit form, headless mode)
3. Optionally load custom answers from a JSON file
4. Click "Fill Form"

### Command Line Mode

Basic usage:
```bash
python main.py "https://forms.gle/your-form-url"
```

Advanced usage:
```bash
python main.py "https://forms.gle/your-form-url" \
    --custom-answers answers.json \
    --submit \
    --headless
```

### Custom Answers Format

Create a JSON file with your custom answers:
```json
{
  "What is your name?": "John Doe",
  "What is your email?": "john@example.com",
  "How old are you?": "25",
  "What is your favorite color?": "Blue"
}
```

## Configuration

Edit `config.py` or set environment variables:

- `HEADLESS_MODE`: Run browser in background (True/False)
- `DEFAULT_AI_PROVIDER`: Choose between 'openai' or 'gemini'
- `BROWSER_WAIT_TIMEOUT`: Timeout for page loading (seconds)
- `MAX_RETRIES`: Number of retry attempts for failed operations

## How It Works

1. **Form Detection**: The tool detects if the URL is a Google Form
2. **Field Parsing**: Automatically identifies all form fields and their types
3. **Answer Generation**: 
   - Uses AI agents (ChatGPT/Gemini) for intelligent answers
   - Falls back to custom answers if provided
   - Uses default answers as last resort
4. **Form Filling**: Automatically fills each field based on its type
5. **Submission**: Optionally submits the form (if enabled)

## Supported Field Types

- ✅ Text inputs (name, email, number, etc.)
- ✅ Text areas (long text responses)
- ✅ Radio buttons (single choice)
- ✅ Checkboxes (multiple choice)
- ✅ Dropdown menus
- ✅ Required field detection

## Troubleshooting

### Common Issues

1. **"Browser not initialized"**
   - Make sure Chrome is installed
   - Check if ChromeDriver is properly installed

2. **"No AI agents available"**
   - Check your API keys in the `.env` file
   - Ensure you have internet connection

3. **"Form fields not detected"**
   - Verify the URL is a Google Form
   - Try disabling headless mode to see what's happening

4. **"Failed to fill field"**
   - Some forms may have custom JavaScript
   - Try using custom answers for problematic fields

### Debug Mode

Enable debug logging by setting `LOG_LEVEL=DEBUG` in your `.env` file.

## Security & Privacy

- 🔒 **No Data Collection**: The tool runs entirely on your local machine
- 🔒 **Secure API Calls**: API keys are stored locally and not transmitted
- 🔒 **No Form Data Storage**: Form data is not saved or logged
- 🔒 **Open Source**: Full source code is available for inspection

## Limitations

- Only works with Google Forms
- Some complex forms with custom JavaScript may not work
- AI answers are generated based on question text only
- Rate limits may apply for AI API usage

## Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Review the logs in `form_filler.log`
3. Open an issue on the project repository

## Changelog

### Version 1.0.0
- Initial release
- AI-powered answer generation
- GUI and command-line interfaces
- Support for all major Google Form field types
- Custom answers support

