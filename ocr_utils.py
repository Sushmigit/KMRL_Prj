from pdf2image import convert_from_path
import pytesseract

def extract_text_from_file(filepath):
    text = ""
    # Convert PDF pages to images
    pages = convert_from_path(filepath)

    for page in pages:
        # Use pytesseract to extract text from each image
        page_text = pytesseract.image_to_string(page)
        text += page_text + "\n\n"

    return text
