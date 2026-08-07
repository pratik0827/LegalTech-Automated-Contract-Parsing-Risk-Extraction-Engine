import fitz  # PyMuPDF
import re

def extract_text_from_pdf(pdf_path):
    """
    Extracts and cleans text from a PDF file.
    Preserves paragraph structure by fixing broken line breaks within paragraphs.
    """
    try:
        doc = fitz.open(pdf_path)
        full_text = ""
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            text = page.get_text("text")
            full_text += text + "\n\n"
            
        doc.close()
        
        # Clean text: remove excessive whitespace and fix broken line breaks
        cleaned_text = clean_text(full_text)
        
        return cleaned_text
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        return ""

def clean_text(text):
    # Replace single newlines with a space if they are not preceded by sentence endings
    text = re.sub(r'(?<![.!?])\n', ' ', text)
    # Condense multiple newlines into two
    text = re.sub(r'\n{3,}', '\n\n', text)
    # Condense multiple spaces
    text = re.sub(r' {2,}', ' ', text)
    return text.strip()
