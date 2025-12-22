def sort_on(items):
    return items["num"]

def get_num_words(text):
    words = text.split()
    return f"Found {len(words)} total words"

def text_to_dict(text):
    char_dict = {}
    lower_text = text.lower()

    for character in lower_text:
        if character in char_dict:
            char_dict[character] += 1
        else:
            char_dict[character] = 1
    
    return char_dict

def dict_to_list(dict):
    character_list = []
    for k, v in dict.items():
        character_list.append({"char": k, "num": v})
    character_list.sort(reverse=True, key=sort_on)
    return character_list