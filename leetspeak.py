import  random
import pyperclip


def eng_to_leet_speak(message):
    """Convert the English string in message and return leetspeak."""
    # Make sure all the keys in 'char_mapping' are lowercase
    char_mapping = {
        'a': ['4', '@', '/-\\'],
        'c': ['('],
        'd': ['|)'],
        'e': ['3'],
        'f': ['ph'],
        'h': [']-[', '|-|'],
        'i': ['1', '!', '|'],
        'k': [']<'],
        'o': ['0'],
        's': ['$', '5'],
        't': ['7', '+'],
        'u': ['|_|'],
        'v': ['\\/'],
    }

    leet_speak = ''
    for char in message:        # Check each character:
        # There is a 70% chance we change the character to leetspeak.
        if char.lower() in char_mapping and random.random() <= 0.70:
            possible_leet_replacements = char_mapping[char.lower()]
            leet_replacement = random.choice(possible_leet_replacements)
            leet_speak = leet_speak + leet_replacement
        else:
            # Don't translate this character:
            leet_speak = leet_speak + char

    return leet_speak


def main():
    print('''L3375P34]< (leetspeak)
    
Enter your leet message:
    ''')

    english = input('> ')
    print()
    leet_speak = eng_to_leet_speak(english)
    print(leet_speak)

    pyperclip.copy(leet_speak)
    print('(Copied leetspeak to clipboard.)')


# If this program was run (instead of imported), run the game:
if __name__ == '__main__':
    main()