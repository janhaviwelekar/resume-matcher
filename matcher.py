from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load once at module level (cached by Python)
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
model = SentenceTransformer(MODEL_NAME)


def get_embedding(text: str) -> np.ndarray:
    """Convert text to a semantic embedding vector."""
    return model.encode([text])


def compute_match_score(job_description: str, resume_text: str) -> dict:
    """
    Returns a match score and breakdown between a JD and a resume.
    Score is between 0 and 1 (higher = better match).
    """
    jd_embedding = get_embedding(job_description)
    resume_embedding = get_embedding(resume_text)

    score = cosine_similarity(jd_embedding, resume_embedding)[0][0]
    score = float(score)

    # Interpret the score
    if score >= 0.75:
        label = "Excellent Match ✅"
        color = "green"
    elif score >= 0.55:
        label = "Good Match 🟡"
        color = "orange"
    elif score >= 0.40:
        label = "Partial Match ⚠️"
        color = "orange"
    else:
        label = "Poor Match ❌"
        color = "red"

    return {
        "score": round(score * 100, 2),   # as percentage
        "raw": score,
        "label": label,
        "color": color,
    }


def extract_keywords(text: str, top_n: int = 10) -> list[str]:
    """
    Simple keyword extraction — finds important words by
    filtering stopwords. (No extra NLP libs needed.)
    """
    import re
    stopwords = {
        "and", "the", "is", "in", "at", "of", "to", "a", "for",
        "with", "on", "an", "as", "be", "that", "are", "was",
        "were", "have", "has", "will", "we", "you", "our", "your",
        "this", "their", "or", "by", "from", "it", "its", "not",
        "they", "but", "can", "do", "all", "more", "than", "also"
    }
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    freq = {}
    for word in words:
        if word not in stopwords:
            freq[word] = freq.get(word, 0) + 1
    sorted_words = sorted(freq, key=freq.get, reverse=True)
    return sorted_words[:top_n]


def find_common_keywords(jd: str, resume: str) -> tuple[list, list]:
    """Returns (matched_keywords, missing_keywords)."""
    jd_keywords = set(extract_keywords(jd, top_n=20))
    resume_keywords = set(extract_keywords(resume, top_n=20))

    matched = list(jd_keywords & resume_keywords)
    missing = list(jd_keywords - resume_keywords)

    return matched, missing