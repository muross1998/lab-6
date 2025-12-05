from nodebox.graphics import *
import math


angle = 0

def draw(canvas):
    global angle
    background(0.1, 0.1, 0.1)
    translate(canvas.width / 2, canvas.height / 2)
    rotate(angle)
    size = 150 + math.sin(angle * 0.1) * 50
    fill(1, 0.2, 0.2, 0.7) 
    rect(-size/2, -size/2, size, size)
    angle = angle + 2

canvas.run(draw)
