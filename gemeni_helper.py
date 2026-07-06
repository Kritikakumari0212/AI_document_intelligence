import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)
def generate_summary(document_text):
    prompt=f"""Summarize the following document:{document_text}"""

    response=model.generate_content(prompt)
    return response.text
def ask_question(document_text,question):
    prompt=f"""Document:{document_text} Question:{question}
    Instructions:
    - Answer ONLY what is asked.
    - Do not provide extra information.
    - If the question asks for qualification, return only the qualification details.
    - If the answer is not present, say "Information not found in document."
    - Keep the answer concise.
    Answer based only on the document."""
    response=model.generate_content(prompt)
    return response.text