
import re
import numpy as np

def analyze_essay(text):

    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]

    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    if len(words) < 20 or not sentences:
        return {
            "error": "Please enter at least 50 words."
        }

    sentence_lengths = [len(s.split()) for s in sentences]

    avg_sentence_length = float(np.mean(sentence_lengths))
    sentence_variation = float(np.std(sentence_lengths))

    unique_words = len(set(words))
    vocabulary_diversity = unique_words / len(words)

    return {
        "word_count": len(words),
        "sentence_count": len(sentences),
        "average_sentence_length": round(avg_sentence_length, 2),
        "sentence_variation": round(sentence_variation, 2),
        "vocabulary_diversity": round(
            vocabulary_diversity * 100, 2
        ),
        "analysis_note": (
            "These measurements describe writing patterns. "
            "They cannot reliably determine whether AI or a human "
            "wrote the essay."
        )
    }
