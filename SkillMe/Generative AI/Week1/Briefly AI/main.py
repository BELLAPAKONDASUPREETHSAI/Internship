
import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from google import genai

# ==========================================
# CONFIGURATION
# ==========================================

APP_NAME = "BRIEFLY AI"
TAGLINE = "Think clearer. Read less."
MODEL = "gemini-3.5-flash-lite"
OUTPUT_DIR = Path("outputs")

PROMPT_TEMPLATE = """
You are a professional text summarization assistant.

Create a {length} summary of the following text.

Requirements:
1. Preserve the original meaning and important facts.
2. Use clear, natural language.
3. Avoid unnecessary repetition.
4. Extract 3 to 5 important key points.
5. Do not invent information.
6. Keep the summary shorter than the original text whenever possible.

TEXT:
{text}

Format your response as:

SUMMARY:
[Your summary]

KEY POINTS:
- Point 1
- Point 2
- Point 3
"""


# ==========================================
# DISPLAY
# ==========================================

def display_banner():
    print("\n" + "=" * 52)
    print(f"             {APP_NAME}")
    print(f"          {TAGLINE}")
    print("=" * 52)
    print("          AI-Powered Text Summarizer")
    print("-" * 52)


# ==========================================
# INPUT VALIDATION
# ==========================================

def validate_input(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if not path.is_file():
        raise ValueError("The provided path is not a file.")

    if path.suffix.lower() != ".txt":
        raise ValueError("Only .txt files are supported.")

    if path.stat().st_size == 0:
        raise ValueError("The input file is empty.")

    try:
        text = path.read_text(encoding="utf-8").strip()
    except UnicodeDecodeError:
        raise ValueError("The input file must use UTF-8 encoding.")

    if not text:
        raise ValueError("The input file contains no readable text.")

    return text


# ==========================================
# TEXT STATISTICS
# ==========================================

def get_word_count(text):
    return len(text.split())


def display_statistics(original_words, summary_words):
    print("\nSUMMARY STATISTICS")
    print("-" * 35)

    print(f"Original words   : {original_words}")
    print(f"Output words     : {summary_words}")

    if original_words == 0:
        print("Word comparison : Not available")
        return

    difference = (
        (original_words - summary_words) / original_words
    ) * 100

    if difference > 0:
        print(f"Word reduction   : {difference:.1f}%")
    elif difference < 0:
        print(
            f"Word difference  : {abs(difference):.1f}% "
            "longer than original"
        )
    else:
        print("Word difference  : No change")


# ==========================================
# GEMINI AI INTEGRATION
# ==========================================

def generate_summary(text, length):
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Gemini API key not found. "
            "Configure GEMINI_API_KEY in your .env file."
        )

    client = genai.Client(api_key=api_key)

    prompt = PROMPT_TEMPLATE.format(
        length=length,
        text=text
    )

    print("\n[1/2] Connecting to Gemini AI...")
    print("[2/2] Generating your summary...\n")

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text.strip()


# ==========================================
# EXPORT SUMMARIES
# ==========================================

def save_summary(summary, input_file, length, output_format):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"briefly_{length}_{timestamp}"

    extension = "md" if output_format == "markdown" else "txt"

    output_path = OUTPUT_DIR / f"{file_name}.{extension}"

    if output_format == "markdown":
        content = (
            "# Briefly AI Summary\n\n"
            f"**Source:** {Path(input_file).name}\n\n"
            f"**Summary length:** {length.title()}\n\n"
            f"**Generated:** {datetime.now():%Y-%m-%d %H:%M}\n\n"
            "---\n\n"
            f"{summary}\n"
        )

    else:
        content = (
            "BRIEFLY AI SUMMARY\n"
            f"{'=' * 45}\n"
            f"Source: {Path(input_file).name}\n"
            f"Length: {length.title()}\n\n"
            f"{summary}\n"
        )

    output_path.write_text(content, encoding="utf-8")

    return output_path


# ==========================================
# MAIN APPLICATION
# ==========================================

def main():
    parser = argparse.ArgumentParser(
        description="Briefly AI - Intelligent text summarization"
    )

    parser.add_argument(
        "file",
        help="Path to the .txt file to summarize"
    )

    parser.add_argument(
        "--length",
        choices=["short", "medium", "long"],
        default="medium",
        help="Summary length (default: medium)"
    )

    parser.add_argument(
        "--export",
        choices=["txt", "markdown", "none"],
        default="markdown",
        help="Output format (default: markdown)"
    )

    args = parser.parse_args()

    display_banner()

    try:
        original_text = validate_input(args.file)

        original_words = get_word_count(original_text)

        print(f"Input file       : {Path(args.file).name}")
        print(f"Original words   : {original_words}")
        print(f"Summary length   : {args.length.title()}")

        summary = generate_summary(
            original_text,
            args.length
        )

        print("\n" + "=" * 52)
        print("                 YOUR SUMMARY")
        print("=" * 52)
        print(summary)
        print("=" * 52)

        summary_words = get_word_count(summary)

        display_statistics(
            original_words,
            summary_words
        )

        if args.export != "none":
            output_path = save_summary(
                summary,
                args.file,
                args.length,
                args.export
            )

            print(f"\nExported to      : {output_path.resolve()}")

        print("\nBriefly AI completed successfully!")

    except FileNotFoundError as error:
        print(f"\nINPUT ERROR: {error}")
        sys.exit(1)

    except (ValueError, RuntimeError) as error:
        print(f"\nAPPLICATION ERROR: {error}")
        sys.exit(1)

    except Exception as error:
        print(f"\nUNEXPECTED ERROR: {error}")
        print("Check your internet connection and Gemini API settings.")
        sys.exit(1)


if __name__ == "__main__":
    main()
