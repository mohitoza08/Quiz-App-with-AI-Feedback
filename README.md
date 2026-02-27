# Quiz App with AI Feedback

An interactive quiz application built with Streamlit that tests users on various subjects and provides AI-powered personalized feedback.

## Features

- **Multiple Subjects**: Test your knowledge in Python, Math, and Science
- **Instant Feedback**: Get immediate results after each answer
- **AI-Powered Feedback**: Receive personalized encouragement and study tips using Groq's Llama 3.1 model
- **Learning Prediction**: Get insights into your learning speed based on performance
- **Beautiful UI**: Clean interface with progress tracking and celebrations

## Tech Stack

- **Streamlit** - Web framework
- **Groq API** - AI-powered feedback (Llama 3.1 8B Instant)
- **Python** - Core language

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the app:
```bash
streamlit run app.py
```

2. Open your browser to `http://localhost:8501`

3. Select a subject and start the quiz

4. Enter your Groq API key in the sidebar to get AI feedback (get free key at [console.groq.com](https://console.groq.com))

## Project Structure

- `app.py` - Main Streamlit application
- `model.py` - Simple feedback and prediction logic
- `ai_assistant.py` - Groq API integration for AI feedback
- `requirements.txt` - Python dependencies

## Screenshots

The app features:
- Subject selection
- Quiz interface with multiple choice questions
- Results page with score and percentage
- AI-generated personalized feedback

## License

MIT License
