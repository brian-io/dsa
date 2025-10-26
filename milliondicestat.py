import time, random

print('''Million Dice Roll Statistics Simulator

Enter how many six-sided dice you want to roll.
''')

num_of_dice = int(input('> '))

# Set up a dictionary to store the results of each dice roll:
results = {}

for i in range(num_of_dice, (num_of_dice * 6) + 1):
    results[i] = 0


# Simulate dice rolls:
print('Simulating 1,000,000 rolls of {} dice...'.format(num_of_dice))
last_print_time = time.time()
for i in range(1000_000):
    if time.time() > last_print_time + 1:
        print('{}% done...'.format(round(i / 10_000, 1)))
        last_print_time = time.time()

    total = 0
    for j in range(num_of_dice):
        total = total + random.randint(1, 6)
    results[total] = results[total] + 1

print(results)
# Display results:
print('TOTAL - ROLLS - PERCENTAGE')
for i in range(num_of_dice, (num_of_dice * 6) + 1):
    roll = results[i]
    percentage = round(results[i] / 10_000, 1)
    print('{} - {} rolls - {}%'.format(i, roll, percentage))
