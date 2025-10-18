from stats import num_words, character_count, sort_mtl
import sys

def main(book):
    num_words_in_book = num_words(book)
    char_count = sort_mtl(book)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words_in_book} total words.")
    print("--------- Character Count -------")
    for i in char_count:
        print(f"{i["char"]}: {i["num"]}")
    print("============= END ===============")


if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    path_to_book = sys.argv[1]
    main(path_to_book)
