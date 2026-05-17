from sense_hat import SenseHat
from time import sleep
from random import randint
sense = SenseHat()

r = randint(1,2)
t = randint(0,7)
b = 5
flag = "up"
flag2 = "left"
while True:
    if not (r == 7) or (r == 7 and (t == b or t == b-1 or t == b-2)):
        sense.set_pixel(t, r, [255,0,0])
        sense.set_pixel(b,7, [0,255,0])
        sense.set_pixel(b-1,7, [0,255,0])
        sense.set_pixel(b-2,7, [0,255,0])
        sleep(0.5)
        sense.clear()
            
        if r == 0:
            flag = "down"
        if r == 7:
            flag = "up"
            
        if flag == "up":
            r = r-1
        else:
            r = r+1
        
        if t == 0:
            flag2 = "right"

        if t == 7:
            flag2 = "left"


        if flag2 == "left":
            t = t-1
        else:
            t = t+1

       

        print ("r ={0}, t = {1}".format(r, t))
    else:
        break

    for event in sense.stick.get_events():
        if event.direction == "left" and b>2:
            b = b-1
        if event.direction == "right" and b<7:
            b = b+1
            


sense.show_message("GAME OVER", scroll_speed = 0.1)
