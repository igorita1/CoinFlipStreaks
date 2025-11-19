import random
numberOfStreaks = 0
for experimentNumber in range(10000):
    # Code that creates a list of 100 'heads' or 'tails' values.
    tosses = []
    for i in range(100):
        flip = random.randint(0,1)
        if flip == 0:
            tosses.append("H")
        else:
            tosses.append("T")

    #Code that checks if there is a streak of 6 heads or tails in a row.
    streaks = 0
    prevItem = tosses[0]
    for i in range(1, len(tosses)):
        nextItem = tosses[i]
        if prevItem == nextItem:
            streaks += 1
        else:
            streaks = 0
        if streaks == 6:
            numberOfStreaks += 1
            streaks = 0
        prevItem = nextItem
print('Chance of streak: %s%%' % (numberOfStreaks / 100))
print(numberOfStreaks)