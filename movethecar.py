import pgzrun
import random

WIDTH = 600
HEIGHT = 600
car = Actor("car.png")
msg = ""

def draw():
    screen.fill("#000000")
    car.draw()
    screen.draw.text(msg,center=(400,10),fontsize=24,color="red")
def update():
    if keyboard.left:
        car.x-=10
    if keyboard.right:
        car.x+=10
    if keyboard.up:
        car.y-=10
    if keyboard.down:
        car.y+=10

def car_pos():
    car.x=random.randint(70,600-70)
    car.y=random.randint(66,600-66)

def on_mouse_down(pos):
    global msg
    if car.collidepoint(pos):
        msg="nice shot!"
        car_pos()   
    else:
        msg="missed!"

pgzrun.go()