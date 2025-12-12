import pypdf
import os

pdf_path = os.path.join('d:\\projects\\indiamart\\blwebapp\\hackathon-new\\samples', 'Welcome Call 2  - Sheet1.pdf')
output_path = 'pdf_extraction_simple.txt'

try:
    print(f"Reading {pdf_path}...")
    reader = pypdf.PdfReader(pdf_path)
    
    full_text = ""
    for i, page in enumerate(reader.pages):
        # Default extraction is faster
        text = page.extract_text()
        full_text += f"\n--- Page {i+1} ---\n{text}\n"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(full_text)
        
    print(f"Extraction complete. Saved to {output_path}")
    print(full_text[:500])

except Exception as e:
    print(f"Error reading PDF: {e}")
