import re
import nltk

# Download NLTK resources quietly
try:
    nltk.download('stopwords', quiet=True)
except:
    pass

from nltk.corpus import stopwords

# Stopwords list (expand to remove generic words like 'experience', 'proficient')
try:
    STOPWORDS = set(stopwords.words('english'))
except:
    STOPWORDS = {
        'the','and','is','in','to','of','a','for','on','with','that','this',
        'as','are','it','by','an','be','or','from','at','which', 'experience', 'proficient'
    }

# Optional: normalize common skill variations
NORMALIZE_MAP = {
    "c plus plus": "c++",
    "csharp": "c#",
    "nodejs": "node.js",
    "rest api": "rest-api",
    "machine learning": "ml",
    "deep learning": "dl",
}

def clean_text(text: str) -> str:
    """
    Clean text while preserving tech skill characters: + # . -
    """
    text = text.lower() if text else ""
    text = re.sub(r'\S+@\S+', ' ', text)  # remove emails
    text = re.sub(r'http\S+|www\.\S+', ' ', text)  # remove URLs
    # Keep letters, numbers, +, #, ., - for tech skills
    text = re.sub(r"[^a-z0-9\+\#\.\- ]", " ", text)
    tokens = re.findall(r"[a-z0-9\+\#\.\-]+", text)
    tokens = [t for t in tokens if t not in STOPWORDS and len(t) > 1]
    return " ".join(tokens)

def extract_keywords(text: str) -> set:
    """
    Extract keywords from text and normalize common variations
    """
    tokens = set(clean_text(text).split())
    # Normalize tokens using NORMALIZE_MAP
    normalized_tokens = set(NORMALIZE_MAP.get(token, token) for token in tokens)
    return normalized_tokens
