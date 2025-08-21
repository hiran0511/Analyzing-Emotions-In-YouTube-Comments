import re
import unicodedata

def extract_pure_text(text):
    # Normalize text to NFC (to standardize special Unicode characters)
    normalized_text = unicodedata.normalize('NFC', text)
    
    # Keep only letters, numbers, spaces, and selected special characters (.,!)
    pure_text = re.sub(r'[^a-zA-Z0-9\s.,!]', '', normalized_text)
    
    # Optionally remove extra spaces
    pure_text = re.sub(r'\s+', ' ', pure_text).strip()
    
    return pure_text

"""# Example usage
text = "I ❤️ Python! It's great for #coding123, and more... 😊💻🚀"
clean_text = extract_pure_text(text)
print(clean_text)
"""