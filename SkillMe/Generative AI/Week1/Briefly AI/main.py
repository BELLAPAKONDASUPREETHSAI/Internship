import os
import argparse
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-3.5-flash-lite"

def summarize_text(text, length):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing. Check your .env file.")

    length_guide = {
        "short": "Write a concise summary in 2-3 sentences.",
        "medium": "Write a clear summary in 5-7 sentences.",
        "long": "Write a detailed summary covering all important ideas."
    }

    prompt = f"""
You are Briefly AI, a professional text summarization assistant.

Summarize the following text.
{length_guide[length]}

After the summary, provide 3-5 important key points.
Use clear headings and simple language.
Do not invent information that is not in the original text.

TEXT:
{text}
"""

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("The AI returned an empty response.")

    return response.text


def main():
    parser = argparse.ArgumentParser(
        description="Briefly AI - Think clearer. Read less."
    )
    parser.add_argument("file", help="Path to the text file")
    parser.add_argument(
        "--length",
        choices=["short", "medium", "long"],
        default="medium",
        help="Choose summary length"
    )

    args = parser.parse_args()
    file_path = Path(args.file)

    if not file_path.is_file():
        print(f"Error: File not found: {file_path}")
        return

    try:
        text = file_path.read_text(encoding="utf-8").strip()

        if not text:
            print("Error: The input file is empty.")
            return

        print("\n" + "=" * 52)
        print("                 BRIEFLY AI")
        print("          Think clearer. Read less.")
        print("=" * 52)
        print(f"\nSummary length: {args.length.title()}")
        print("\nGenerating your summary...\n")

        result = summarize_text(text, args.length)

        print("-" * 52)
        print(result)
        print("-" * 52)
        print("\nSummary generated successfully!")

    except Exception as error:
        print(f"\nSomething went wrong: {error}")
        print("Please check your internet connection and API configuration.")


if __name__ == "__main__":
    main()

