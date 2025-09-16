from pico2d import *
import math

open_canvas(800, 600)
grass = load_image('grass.png')
character = load_image('character.png')

def move_rectangle():
    x, y = 400, 90
    while x < 750:
        x += 5
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        delay(0.01)
    while y < 550:
        y += 5
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        delay(0.01)
    while x > 50:
        x -= 5
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        delay(0.01)
    while y > 90:
        y -= 5
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        delay(0.01)
    while x < 400:
        x += 5
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        delay(0.01)

def move_circle():
    angle = 3.14/2
    while angle > -3*3.14/2:
        x = 400 + 230 * math.cos(angle)
        y = 320 + 230 * math.sin(angle)
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        delay(0.01)
        angle -= 0.05

while True:
    move_rectangle()
    move_circle()

close_canvas()


