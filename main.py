from stats import get_num_words, text_to_dict

def get_book_text(file):
    with open(file) as f:
        file_contents = f.read()
    return file_contents

def main():
    #print(get_num_words(get_book_text("books/frankenstein.txt")))
    print(text_to_dict(get_book_text("books/frankenstein.txt")))


main()
