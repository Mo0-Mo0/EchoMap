import re


STOPWORDS = {"and", "or", "but", "that", "this", "is", "are", "am", "not", "do", "does"}

def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def tokenize(text: str) -> list[str]:
    tokens = normalize(text).split()
    return [n for n in tokens if n not in STOPWORDS]

def phrase_tokens_match(tokens: list[str], phrase: str) -> bool:
    phrase_tokens = phrase.split()
    return all(any(t.startswith(p) for t in tokens) for p in phrase_tokens)