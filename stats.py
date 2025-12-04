# Helper function to count words in the text   
def get_word_count(text):
    words = text.split()
    return len(words)

def sort_on(items):
    return items['num']

# Helper function to count occurrences of each character in the text
def get_character_count(text):
    char_count_list = [] # List of dictionaries to hold character counts
    for char in text:
        if char.isalpha():  # Consider only alphabetic characters
            char = char.lower()
            # Check if character is already in the list
            found = False
            for entry in char_count_list:
                if entry.get('char') == char:
                    entry['num'] += 1
                    found = True
                    break
            if not found:
                char_count_list.append({'char': char, 'num': 1})
    char_count_list.sort(key=sort_on, reverse=True)
    return char_count_list