#Returns a string with book contents
def get_book_text(path):
    with open(path, "r") as f:
        book_text = f.read()
    return book_text


#Counts how many words in book
def num_words(path):
    text = get_book_text(path)
    words = text.split()
    return len(words)


#Counts how often each character appears
def character_count(path):
    text = get_book_text(path)
    lower_text = text.lower()
    char_count = {}
    for i in lower_text:
        if i in char_count:
            char_count[i] += 1
        else:
            char_count[i] = 1
    return char_count


#Sorts by character count
def sort_mtl(path):
    character_dict = character_count(path)
    character_list = []
    for i in character_dict:
        if i.isalpha():
            char_dict={"char": i, "num": character_dict[i]}
            character_list.append(char_dict)
        else:
            pass
    #define sorting key
    def sort_on(char):
        return char["num"]
    character_list.sort(reverse=True, key=sort_on)
    return(character_list)

