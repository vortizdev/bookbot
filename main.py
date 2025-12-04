from stats import get_word_count, get_character_count
import sys

# main.py
def main():
    if sys.argv and len(sys.argv) > 1: # Check for command-line argument
        book_path = sys.argv[1]
    else:
        print("No book path provided. Try again.")
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1) # Exit if no argument is provided
    book_text = get_book_text(book_path)
    num_words = get_word_count(book_text)
    char_count = get_character_count(book_text)
    print_report(book_path, num_words, char_count)
    
   
# Helper function to read book text from a file 
def get_book_text(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

# Helper function to print the analysis report  
def print_report(book_path, num_words, char_count):
    print('============ BOOKBOT ============')
    print(f'Analyzing book found at {book_path}...')
    print('----------- Word Count ----------')
    print(f'Found {num_words} total words.')
    print('------- Character Count ---------')
    for entry in char_count:
        print(f"{entry['char']}: {entry['num']}")

main()