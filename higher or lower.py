from sense_hat import SenseHat
from random import randint
sense = SenseHat()

r = randint(1,10)
for x in range(0,100):
    a = int(input('Enter your guess between 1 and 10: '))

    if (a == r):
        sense.show_message("Well Done!", scroll_speed = 0.075)
        exit()

    if (a < r):
        sense.show_message("Higher", scroll_speed = 0.075)

    if (a > r):
        sense.show_message("Lower", scroll_speed = 0.075)

sense.show_message("You Lose!", scroll_speed = 0.075)
