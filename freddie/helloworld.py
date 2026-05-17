from sense_hat import SenseHat
from random import randrange

sense = SenseHat()

answer = randrange(10)

for i in range(5):
    guess = int(raw_input())
    
    if answer == guess:
        sense.show_message("Correct!!;]", text_colour=(0,255,0))
        quit()
    elif answer < guess:
        sense.show_message("Lower")
    elif answer > guess:
        sense.show_message("Higher")

sense.show_message("No more guesses!!:/")
