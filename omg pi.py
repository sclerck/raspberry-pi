from sense_hat import SenseHat
from time import sleep
from random import randint
from random import random

sense = SenseHat()

for x in range(0, 4): 
     r1 = randint(0,255)
     r2 = randint(0,255)
     r3 = randint(0,255)
     r = random()
     sense.show_message("Hi dad!", scroll_speed=r, text_colour=[r1,r2,r3])

