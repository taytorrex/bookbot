import sys

from stats import book_word_count, get_chars_dict, sort_chars_dict

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath = sys.argv[1]
    book_text = get_book_text(filepath)
    character_dictionary = get_chars_dict(book_text)
    sorted_list_dict = sort_chars_dict(character_dictionary)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}")
    print("----------- Word Count ----------")
    print(f"Found {book_word_count(book_text)} total words")
    print("--------- Character Count -------")
    for c in sorted_list_dict:
        print(f"{c["char"]}: {c["num"]}")
    print("============= END ===============")

main()