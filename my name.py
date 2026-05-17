from sense_hat import SenseHat
sense = SenseHat ()
sense.show_message("Hello my name is Ethan")
while True:
    sense.show_message("Astro pi is awesome!!",scroll_speed=0.05, text_colour=[255,255,0], back_colour=[0,0,25])
