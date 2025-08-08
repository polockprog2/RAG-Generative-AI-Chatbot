from PIL import Image
import pytesseract

def extract_text_from_image(image_path):
    """
    Extract text from an image file using pytesseract.
    Args:
        image_path (str): Path to the image file.
    Returns:
        str: Extracted text from the image.
    """
    try:
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image)
        return text
    except Exception as e:
        return f"Error processing image: {e}"
