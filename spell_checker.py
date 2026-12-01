
import re
from textblob import Word


# 1. Extract words from text
def extract_words(text):
    return re.findall(r"\b[A-Za-z]+\b", text)


# 2. Calculate Levenshtein Distance
def levenshtein_distance(word1, word2):

    word1 = word1.lower()
    word2 = word2.lower()

    rows = len(word1) + 1
    cols = len(word2) + 1

    dp = [[0] * cols for _ in range(rows)]

    # Initialize first column
    for i in range(rows):
        dp[i][0] = i

    # Initialize first row
    for j in range(cols):
        dp[0][j] = j

    # Calculate minimum edit operations
    for i in range(1, rows):
        for j in range(1, cols):

            if word1[i - 1] == word2[j - 1]:
                cost = 0
            else:
                cost = 1

            dp[i][j] = min(
                dp[i - 1][j] + 1,       # Deletion
                dp[i][j - 1] + 1,       # Insertion
                dp[i - 1][j - 1] + cost  # Substitution
            )

    return dp[rows - 1][cols - 1]


# 3. Get spelling suggestions
def get_suggestions(word, limit=5):

    word = word.lower()

    try:
        candidates = Word(word).spellcheck()
    except Exception:
        return []

    # Rank candidates using edit distance and frequency
    ranked = []

    for candidate, probability in candidates:

        distance = levenshtein_distance(word, candidate)

        ranked.append({
            "word": candidate,
            "distance": distance,
            "probability": probability
        })

    ranked.sort(
        key=lambda item: (
            item["distance"],
            -item["probability"]
        )
    )

    return ranked[:limit]


# 4. Detect spelling mistakes
def check_spelling(text):

    words = extract_words(text)

    mistakes = {}

    for word in words:

        suggestions = get_suggestions(word)

        if not suggestions:
            continue

        best_word = suggestions[0]["word"]

        if best_word != word.lower():

            if word.lower() not in mistakes:

                mistakes[word.lower()] = {
                    "original": word,
                    "count": 0,
                    "suggestions": suggestions
                }

            mistakes[word.lower()]["count"] += 1

    return mistakes


# 5. Generate corrected text
def correct_text(text, mistakes):

    def replace_word(match):

        original = match.group()

        key = original.lower()

        if key in mistakes:

            suggestions = mistakes[key]["suggestions"]

            if suggestions:

                corrected = suggestions[0]["word"]

                # Preserve capitalization
                if original.isupper():
                    return corrected.upper()

                elif original.istitle():
                    return corrected.capitalize()

                return corrected

        return original

    return re.sub(r"\b[A-Za-z]+\b", replace_word, text)
