# Briefly AI
### Think clearer. Read less.

**Briefly AI** is a Python-based AI text summarization application powered by Google's Gemini API. It transforms lengthy text documents into concise, structured summaries with automatically extracted key points.

## Features

- AI-powered text summarization using Google Gemini
- Three summary lengths: Short, Medium, and Long
- Automatic extraction of important key points
- Text file input with validation
- Summary statistics and word-count analysis
- Export summaries as TXT or Markdown files
- Option to display summaries without exporting
- Secure API key management using environment variables
- Clear command-line interface
- Error handling for common input and API issues

## Technology Stack

- Python 3.13
- Google Gemini API
- Google GenAI SDK
- Python-dotenv

## Project Structure

```text
Briefly AI/
│
├── main.py
├── sample.txt
├── requirements.txt
├── .env.example
├── .gitignore
│
└── outputs/
    └── Generated summaries
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/BELLAPAKONDASUPREETHSAI/Internship.git
```

### 2. Navigate to the project folder

```bash
cd "Internship/SkillMe/Generative AI/Week1/Briefly AI"
```

### 3. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your Gemini API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your own Gemini API key.

**Security:** Never upload your `.env` file or share your API key publicly.

## Usage

Run the application with a text file:

```bash
python main.py sample.txt
```

### Choose summary length

Short:

```bash
python main.py sample.txt --length short
```

Medium:

```bash
python main.py sample.txt --length medium
```

Long:

```bash
python main.py sample.txt --length long
```

### Choose export format

Markdown (default):

```bash
python main.py sample.txt --length medium --export markdown
```

Plain text:

```bash
python main.py sample.txt --length short --export txt
```

Display without exporting:

```bash
python main.py sample.txt --length long --export none
```

Generated summaries are saved automatically in the `outputs/` directory when exporting is enabled.

## Demo Results

Tested using `sample_long.txt` with Medium summary length.

| Metric | Result |
|---|---:|
| Original text | 229 words |
| Generated output | 153 words |
| Word reduction | **33.2%** |

The application successfully generated a summary, extracted four key points, displayed statistics, and exported the result as a Markdown file.

## Learning Outcomes

This project provided practical experience with:

- Python application development
- Generative AI integration
- Gemini API communication
- Environment variable management
- Command-line argument handling
- File processing and validation
- Exception handling
- Git and GitHub project management

## Internship

**Program:** SkillMe Generative AI Internship  
**Project:** Week 1 – AI Text Summarization  
**Developer:** Supreeth Sai

## License

This project is intended for educational and learning purposes.
