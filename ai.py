import re

def generate_summary(text):
    if not text.strip():
        return "No text found."

    sentences = re.split(r'(?<=[.!?])\s+', text)

    return " ".join(sentences[:5])


def extract_keywords(text):

    words = re.findall(r'\b[A-Za-z]{5,}\b', text.lower())

    stop_words = {
        "about","their","there","which","would","could",
        "should","student","students","lecture","notes"
    }

    keywords = []

    for word in words:
        if word not in stop_words and word not in keywords:
            keywords.append(word)

    return ", ".join(keywords[:15])


def generate_quiz(text):

    keywords = extract_keywords(text).split(",")

    quiz = []

    for word in keywords[:5]:
        word = word.strip()

        if word:
            quiz.append(f"What is {word}?")

    return "\n".join(quiz)