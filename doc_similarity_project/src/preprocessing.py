import string


def clean_text(text):
    text = text.lower()
    translator = str.maketrans("", "", string.punctuation)
    return text.translate(translator)


def tokenize(text):
    cleaned = clean_text(text)
    tokens = cleaned.split()
    return tokens


def create_shingles(tokens, k=2):
    shingles = []
    if len(tokens) < k:
        return shingles

    for i in range(len(tokens) - k + 1):
        shingle = " ".join(tokens[i:i + k])
        shingles.append(shingle)
    return shingles
