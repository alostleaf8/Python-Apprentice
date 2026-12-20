"""
Programmable turtle graphics

Use what you've learned about lists, loops, cycle, slice and zip to draw a pattern
"""
from itertools import cycle
import turtle

t = turtle.Turtle() # Create a turtle like in previous programs, like 40_Crazy_Tina.py
t.speed(5)  # Speeds up drawing to see the pattern faster
t.pensize(3)  # Makes the colors easier to see

colors = ['#FF007E', "#F85594", "#F61CAD", "#E640EF", "#F888E4"]
def star_drawing():  
  directions = [ # Create a list of directions and angles
      (144,100),     # (144, 100) means (angle, distance)
      (144, 100),
      (144, 100),
      (144, 100),
      (144, 100),
  ]    
  for color, (angle, distance) in zip(cycle(colors), directions[:]*3):
    t.color(color)
    t.forward(distance)
    t.left(angle)
    t.left(6)
star_drawing()
t.penup()
t.goto(-50,-30)
t.pendown()
star_drawing()
t.penup()
t.left(90)
t.forward(150)
t.right(120)
t.forward(100)
t.left(120)
t.pendown()
t.color("red")
t.circle(100, extent = 180, steps = 100)

t.left(90)
t.penup()
t.forward(110)
t.right(135)
t.pendown()
t.forward(30)
t.left(100)
t.forward(30)
t.penup()
t.right(65)
t.forward(110)
t.left(90)

t.color("yellow")
t.pendown()
t.circle(175, extent = 360, steps = 100)
turtle.done() # Don't forget the special way to end a turtle program. 