# PDF Q&A Bot

Ask questions about any PDF file using AI. Built with Python and Groq API (LLaMA 3).

## What it does
- Load any PDF file and ask questions about its content
- Uses Groq API with LLaMA 3 model for fast AI responses
- Implements RAG concept — answers come from the document, not from AI memory

## Tech stack
- Python
- Groq API (LLaMA 3)
- PyPDF2 (PDF reading)
- python-dotenv (API key management)

## How to run
1. Clone the repo
2. Create a virtual environment
   python -m venv .venv
3. Activate it
   .venv\Scripts\activate
4. Install dependencies
   pip install -r requirements.txt
5. Create a .env file and add your Groq API key
   GROQ_API_KEY=your_key_here
6. Run the bot
   python bot.py

## How to use
- Enter your PDF filename when prompted
- Ask any question about the document
- Type 'exit' to quit

## Built by
Yogmaya Aggarwal — B.Tech ECE, College of Technology Pantnagar
