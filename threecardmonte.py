import random, time

# Set up the constants
NUM_SWAPS = 16
DELAY     = 0.8

# The card suit characters:
HEARTS = chr(9829)
DIAMONDS = chr(9830)
SPADES = chr(9824)
CLUBS = chr(9827)

# The indexes of a 3-card list:
LEFT = 0
MIDDLE = 1
RIGHT = 2


def display_cards(cards):
    """Display the cards in 'cards', which is a list of (rank, suit) tuples"""

    rows = ['', '', '', '', '']     # Stores the text to display

    for i, card in enumerate(cards):
        rank, suit = card
        rows[0] += '____  '       # Print the top line of the card
        rows[1] += '|{} | '.format(rank.ljust(2))
        rows[2] += '| {} | '.format(suit)
        rows[3] += '|_{}| '.format(rank.rjust(2, '_'))

    # Print each row on the screen:
    for i in range(5):
        print(rows[i])


def get_random_card():
    """Returns a random card that is NOT the Queen of Hearts."""

    while True:     # Make cards until you get a non-queen of hearts
        rank = random.choice(list('23456789AJQK') + ['10'])
        suit = random.choice([HEARTS, DIAMONDS, SPADES, CLUBS])

        # Return the card as long as it's not the Queen of Hearts:
        if rank != 'Q' and suit != HEARTS:
            return (rank, suit)


print('Three-Card Monte')
print()
print('Find the red lady (the Queen of Hearts)! Keep an eye on how')
print('the cards move.')
print()

cards = [('Q', HEARTS), get_random_card(), get_random_card()]
random.shuffle(cards)
print('Here are the cards:')
display_cards(cards)
input('Press Enter when you\'re ready to begin...')

# Print the swaps:
for i in range(NUM_SWAPS):
    swap = random.choice(['l-m', 'm-r', 'l-r', 'm-l', 'r-m', 'r-l'])

    if swap == 'l-m':
        print('swapping left and middle...')
        cards[LEFT], cards[MIDDLE] = cards[MIDDLE], cards[LEFT]
    elif swap == 'm-r':
        print('swapping middle and right...')
        cards[MIDDLE], cards[RIGHT] = cards[RIGHT], cards[MIDDLE]
    elif swap == 'l-r':
        print('swapping left and right...')
        cards[LEFT], cards[RIGHT] = cards[RIGHT], cards[LEFT]
    elif swap == 'm-l':
        print('swapping middle and left...')
        cards[MIDDLE], cards[LEFT] = cards[LEFT], cards[MIDDLE]
    elif swap == 'r-m':
        print('swapping right and middle...')
        cards[RIGHT], cards[MIDDLE] = cards[MIDDLE], cards[RIGHT]
    elif swap == 'r-l':
        print('swapping right and left...')
        cards[RIGHT], cards[LEFT] = cards[LEFT], cards[RIGHT]

    time.sleep(DELAY)

# Print several new lines to hide the swaps.
print('\n' * 50)

# Ask the user to find the red lady
while True:     # Keep asking until left, middle or right is entered
    print('Which card has the Queen of Hearts? [LEFT MIDDLE RIGHT]')
    guess = input('> ').upper()

    # Get the index in cards for the position that the player entered:
    if guess in ['LEFT', 'MIDDLE', 'RIGHT']:
        if guess == 'LEFT':
            guess_index = 0
        elif guess == 'MIDDLE':
            guess_index = 1
        elif guess == 'RIGHT':
            guess_index = 2
        break

display_cards(cards)

# Check if player won:
if cards[guess_index] == ('Q', HEARTS):
    print('You won!')
    print('Thanks for playing!')
else:
    print('You lost!')
    print('Thanks for playing, sucker!')


