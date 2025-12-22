from stats import get_num_words, text_to_dict, dict_to_list
import sys

def get_book_text(file):
    with open(file) as f:
        file_contents = f.read()
    return file_contents

def print_report(file, word_count, dict_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file}...")
    print ("----------- Word Count ----------")
    print (f"Found {word_count} total words")
    print ("--------- Character Count -------")
    for item in dict_list:
        if item["char"].isalpha():
            print(f"{item["char"]}: {item["num"]}")
    print("============= END ===============")

def main():
    if len(sys.argv) <= 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        file = sys.argv[1]
        text = get_book_text(file)
        word_count = get_num_words(text)
        dict = text_to_dict(text)
        list = dict_to_list(dict)

        print_report(file, word_count, list)


main()
