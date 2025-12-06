import string

def letter_c(text):
    return sum(1 for ch in text if ch.isalpha())

def word_c(text):
    return len(text.split())

def freq_word(text):
    cleaned_words = []
    for el in text.split():
        el = el.lower().strip(string.punctuation)
        if el:
            cleaned_words.append(el)

    freq = {}
    for w in cleaned_words:
        freq[w] = freq.get(w, 0) + 1

    max_word = max(freq, key=freq.get)
    return max_word, freq[max_word]

def sentence_c(text):
    counter = 0
    for ch in text:
        if ch in ".!?":
            counter += 1
    return counter

def unique_c(text):
    cleaned = set()
    for el in text.split():
        el = el.lower().strip(string.punctuation)
        if el:
            cleaned.add(el)
    return len(cleaned)
