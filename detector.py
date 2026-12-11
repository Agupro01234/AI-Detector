import re
import numpy as np

def analyze_essay(text):

    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]

    words = re.findall(r'\b\w+\b', text.lower())

    if not words or not sentences:
        return {"error": "No valid text found."}

    sentence_lengths = [len(s.split()) for s in sentences]

    avg_sentence_length = np.mean(sentence_lengths)
    sentence_variation = np.std(sentence_lengths)

    unique_words = len(set(words))
    vocabulary_diversity = unique_words / len(words)

    score = 50

    if sentence_variation < 3:
        score += 5

    if vocabulary_diversity < 0.4:
        score += 5

    if avg_sentence_length > 25:
        score += 5

    score = min(score, 65)

    return {
        "ai_probability": round(score, 1),
        "human_probability": round(100 - score, 1),
        "word_count": len(words),
        "sentence_count": len(sentences),
        "notice": "Experimental writing-pattern estimate. "
                  "This does not establish authorship."
    }
