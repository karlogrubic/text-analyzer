import functions

text = input("Enter text: ")
print("Number of words:", functions.word_c(text))
print("Number of letters:", functions.letter_c(text))
word, count = functions.freq_word(text)
print(f"Most frequent word: '{word}' ({count} times)")
print("Number of sentences:", functions.sentence_c(text))
print("Number of different words:", functions.unique_c(text))