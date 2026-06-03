get_text_file = open("text.txt", "r")
string_of_texts = get_text_file.read().lower()

list_of_words = string_of_texts.split()

dictionary = {}

def word_frequency_counter(list_of_words):
    for word in list_of_words:
        word = word.strip(".?,;:'!-_@ #$%^&*+=<> | ( ) [ ]{ }")
        if word in dictionary:
            dictionary[word] += 1
        else:
            dictionary[word] = 1
    return dictionary

x = word_frequency_counter(list_of_words)

for key, value in x.items():
    print(key, ":", value)