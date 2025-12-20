def get_book_text(file):
    with open(file) as f:
        file_contents = f.read()
    return file_contents

def word_count(text):
    words = text.split()
    return f"Found {len(words)} total words"

def main():
    print(word_count(get_book_text("books/frankenstein.txt")))

main()
