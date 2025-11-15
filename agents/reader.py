# ReaderAgent: minimal PDF text extraction + LLM summarization placeholder
import os
from pathlib import Path
try:
    import fitz  # PyMuPDF
except:
    fitz = None

class ReaderAgent:
    def __init__(self, llm_client=None):
        self.llm = llm_client

    def extract_text_from_pdf(self, pdf_path):
        if fitz is None:
            raise RuntimeError('PyMuPDF (fitz) not installed')
        doc = fitz.open(pdf_path)
        text = []
        for page in doc:
            text.append(page.get_text())
        return "\n".join(text)

    def summarize(self, text, max_tokens=512):
        # Placeholder summarizer: truncation. Replace with Gemini/OpenAI calls.
        return text[:1500] + ("..." if len(text) > 1500 else "")
