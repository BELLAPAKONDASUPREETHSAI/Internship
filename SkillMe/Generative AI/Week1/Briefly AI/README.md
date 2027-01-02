# Briefly AI
### Think clearer. Read less.

Briefly AI is an AI-powered text summarization tool that transforms lengthy text into concise, structured, and meaningful summaries using Google's Gemini AI.

## Features
- AI-powered text summarization
- Three summary lengths: Short, Medium, and Long
- Automatic key-point extraction
- Text file input
- Secure API key configuration
- Clean terminal interface
- Error handling

## Technology Stack
- Python 3.13
- Google Gemini API
- Google GenAI SDK
- Python-dotenv

## Installation
Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## API Configuration
Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Never publish your actual API key.

## Usage

```powershell
python main.py sample.txt --length short
python main.py sample.txt --length medium
python main.py sample.txt --length long
```

## Security
- API credentials are stored in `.env`.
- `.env` is excluded from Git using `.gitignore`.
- Never commit private credentials.

## Project Purpose
Developed as part of the SkillMe Generative AI Internship — Week 1.

**Briefly AI — Think clearer. Read less.**