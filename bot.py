import PyPDF2
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

def read_pdf(file_path):
    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        all_text = ""
        for page in reader.pages:
            all_text += page.extract_text()
            return all_text

def ask_question(pdf_text, question):
    prompt = f"""You are a helpful assistant.
Only use the document below to answer.
If answer not found, say so.

DOCUMENT:
{pdf_text[:4000]}

QUESTION: {question}
ANSWER:"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    return response.choices[0].message.content

def main():
    print("=== PDF Q&A Bot ===")
    pdf_file = input("Enter PDF filename: ")
    try:
        pdf_text = read_pdf(pdf_file)
        print(f"Loaded {len(pdf_text)} characters. Ask away!\n")
    except FileNotFoundError:
        print("File not found. Put the PDF in the same folder as bot.py")
        return
    while True:
        q = input("You: ")
        if q.lower() == "exit": break
        if not q.strip(): continue
        print("Bot: thinking...")
        print(f"Bot: {ask_question(pdf_text, q)}\n")

if __name__ == "__main__":
    main()