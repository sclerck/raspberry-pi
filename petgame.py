from sense_hat import SenseHat
from time import sleep
sense = SenseHat()

# declare functions
def show_thirst_face():
	blue = [0,148,255]
	black = [0,0,0]
	yellow = [255,216,0]
	marker = [0,0,0]
	red = [255,0,0]
	
	face = [
	marker, blue, blue, blue, blue, blue, blue, marker,
	blue, blue, yellow, yellow, yellow, yellow, blue, blue,
	blue, yellow, black, yellow, yellow, black, yellow, blue,
	blue, yellow, yellow, yellow, yellow, yellow, yellow, blue,
	blue, yellow, black, black, black, black, yellow, blue,
	blue, yellow, yellow, black, red, black, yellow, blue,
	blue, blue, yellow, yellow, black, yellow, blue, blue,
	marker, blue, blue, blue, blue, blue, blue, marker
	]
	
	sense.set_pixels(face)
	
def show_happy_face():
	blue = [0,148,255]
	black = [0,0,0]
	yellow = [255,216,0]
	marker = [0,0,0]
	
	face = [
	marker, blue, blue, blue, blue, blue, blue, marker,
	blue, blue, yellow, yellow, yellow, yellow, blue, blue,
	blue, yellow, black, yellow, yellow, black, yellow, blue,
	blue, yellow, yellow, yellow, yellow, yellow, yellow, blue,
	blue, yellow, black, yellow, yellow, black, yellow, blue,
	blue, yellow, yellow, black, black, yellow, yellow, blue,
	blue, blue, yellow, yellow, yellow, yellow, blue, blue,
	marker, blue, blue, blue, blue, blue, blue, marker
	]
	
	sense.set_pixels(face)
	
def show_hungry_face():
	blue = [0,148,255]
	black = [0,0,0]
	yellow = [255,216,0]
	marker = [0,0,0]
	red = [255,0,0]
	
	face = [
	marker, blue, blue, blue, blue, blue, blue, marker,
	blue, blue, yellow, yellow, yellow, yellow, blue, blue,
	blue, yellow, black, yellow, yellow, black, yellow, blue,
	blue, yellow, yellow, yellow, yellow, yellow, yellow, blue,
	blue, yellow, yellow, yellow, yellow, yellow, yellow, blue,
	blue, yellow, red, red, red, red, yellow, blue,
	blue, blue, yellow, black, black, yellow, blue, blue,
	marker, blue, blue, blue, blue, blue, blue, marker
	]
	
	sense.set_pixels(face)
	
def show_sad_face():
	blue = [0,148,255]
	black = [0,0,0]
	yellow = [255,216,0]
	marker = [0,0,0]
	
	face = [
	marker, blue, blue, blue, blue, blue, blue, marker,
	blue, blue, yellow, yellow, yellow, yellow, blue, blue,
	blue, yellow, black, yellow, yellow, black, yellow, blue,
	blue, yellow, yellow, yellow, yellow, yellow, yellow, blue,
	blue, yellow, black, black, black, black, yellow, blue,
	blue, yellow, black, yellow, yellow, black, yellow, blue,
	blue, blue, yellow, yellow, yellow, yellow, blue, blue,
	marker, blue, blue, blue, blue, blue, blue, marker
	]
	
	sense.set_pixels(face)
	
def show_tired_face():
	blue = [0,148,255]
	black = [0,0,0]
	yellow = [255,216,0]
	marker = [0,0,0]
	
	face = [
	marker, blue, blue, blue, blue, blue, blue, marker,
	blue, blue, yellow, yellow, yellow, yellow, blue, blue,
	blue, black, black, yellow, yellow, black, black, blue,
	blue, yellow, yellow, yellow, yellow, yellow, yellow, blue,
	blue, yellow, black, black, black, black, yellow, blue,
	blue, yellow, black, yellow, yellow, black, yellow, blue,
	blue, blue, yellow, yellow, yellow, yellow, blue, blue,
	marker, blue, blue, blue, blue, blue, blue, marker
	]
	
	sense.set_pixels(face)
	
def show_dead_face(): #its not really a face but whatever
	blue = [33,0,127]
	black = [0,0,0]
	gray = [64,64,64]
	marker = [0,0,0]
	
	face = [
	blue, blue, blue, black, black, blue, blue, blue,
	blue, blue, black, gray, gray, black, blue, blue,
	blue, blue, black, gray, gray, black, blue, blue,
	blue, black, gray, gray, gray, gray, black, blue,
	blue, black, gray, gray, gray, gray, black, blue,
	blue, black, gray, gray, gray, gray, black, blue,
	blue, black, gray, gray, gray, gray, black, blue,
	black, black, black, black, black, black, black, black
	]
	
	sense.set_pixels(face)

#initial veriables
sleepn = 100 #n stands for need cause functions, yeah.
food = 100
thirst = 100
fun = 100
thingdo = 0

# show happy face
show_happy_face()

#main code
sense.clear()
while True:
	sleep (5)
	sleepn -= 1
	food -= 3
	thirst -= 5
	fun -= 2
	print ("fun = {0}, sleepn = {1}, food = {2}, thirst = {3}".format(fun, sleepn, food, thirst))
	if thirst < 0 or sleepn < 0 or food < 0 or fun < 0:
		show_dead_face()
		break
		
	if thirst < 70:
		show_thirst_face()
		sense.set_pixel(0, 0, [255,0,0])
	elif thirst >= 70:
		sense.set_pixel(0, 0, [0,255,0])
	
	if food < 70:
		show_hungry_face()
		sense.set_pixel(0, 7, [255,0,0])
	elif food >= 70:
		sense.set_pixel(0, 7, [0,255,0])
	
	if fun < 70:
		show_sad_face()
		sense.set_pixel(7, 7, [255,0,0])
	elif fun >= 70:
		sense.set_pixel(7, 7, [0,255,0])
	
	if sleepn < 30:
		show_tired_face()
		sense.set_pixel(7, 0, [255,0,0])
	elif sleepn >= 30:
		sense.set_pixel(7, 0, [0,255,0])
	
	if sleepn >= 30 and fun >= 70 and food >= 70 and thirst >= 70:
		show_happy_face()
		sense.set_pixel(0, 0, [0,255,0])
		sense.set_pixel(0, 7, [0,255,0])
		sense.set_pixel(7, 7, [0,255,0])
		sense.set_pixel(7, 0, [0,255,0])
		
	if thingdo == 0:
		events = sense.stick.get_events()
		if len(events) > 0:
			event = events[-1] # we only care about the most recent event
			if event.direction == "left":
				food += 30
				if food > 100:
					food = 100  
				print ("food increased")
			if event.direction == "right":
				fun += 50     
				if fun > 100:
					fun = 100          
				print ("fun increased")
			if event.direction == "up":
				thirst += 30 
				if thirst > 100:
					thirst = 100  			
				print ("thirst increased")
			if event.direction == "down":
				sleepn = 100
				print ("sleep reset")
			thingdo = 1
	else:
		thingdo -= 1
		

	
