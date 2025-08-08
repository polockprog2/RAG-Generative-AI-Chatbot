# Misc helpers (chunking, encoding, etc.)

def chunk_text(text, chunk_size=300):
    """
    Splits the input text into chunks of specified size.
    Returns a list of text chunks.
    """
    if not text:
        return []
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
    