from sense_hat import SenseHat
from random import randint
from random import random

sense = SenseHat()
 
r1 = randint(0,255)
r2 = randint(0,255)
r3 = randint(0,255)
b1=255-r1
b2=255-r2
b3=255-r3
t = sense.get_temperature()
p = sense.get_pressure()
h = sense.get_humidity()

t = round(t, 1)
p = round(p, 1)
h = round(h, 1)
if t < 18.3 :
     bg = [0,0,100]
      
elif t > 26.7:
      bg = [100,0,0]
else:
     bg = [0,100,0]
     
msg = "Temperature = {0}, pressure = {1}, humidity = {2}".format(t,p,h)
sense.show_message(msg, scroll_speed=0.09, back_colour=bg)     

sense.clear()
