def book_word_count(book):
    word_list = []
    word_list = book.split()
    return len(word_list)

def get_chars_dict(book):
    char_dictionary = {}
    for character in book:
        lowered = character.lower()
        char_dictionary[lowered] = char_dictionary.setdefault(lowered, 0) + 1
    return char_dictionary

def myFunc(e):
    return e["num"]

def sort_chars_dict(c_dictionary):
    c_list_dict = []

    for c in c_dictionary:
        if c.isalpha():
            c_list_dict.append({"char": c, "num": c_dictionary[c]})
    
    c_list_dict.sort(reverse=True, key=myFunc)
    return c_list_dict