"""
Programmable turtle graphics

Use what you've learned about lists, loops, cycle, slice and zip to draw a pattern
"""
from itertools import cycle
import turtle

t = turtle.Turtle() # Create a turtle like in previous programs, like 40_Crazy_Tina.py
t.speed(1)  # Speeds up drawing to see the pattern faster
t.pensize(3)  # Makes the colors easier to see
# Below is a star/spiral pattern drawn
# colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple', 'pink'] # Make a list of colors

# directions = [ # Create a list of directions and angles
#     (144, 150),
#     (144, 150),
#     (144, 150),
#     (144, 150),
#     (144, 150), # Add an (angle, distance) tuple for each line
# ]
# # Zip the colors and directions together, then unpack them. There is a good example of this
# # in 120_More_Iterables.ipynb in the discussion of zip()
# for color, (angle, distance) in zip(cycle(colors), directions[:] * 12):
#   t.color(color)
#   t.forward(distance)
#   t.left(angle)
#   t.left(6)  # Trying to create a small turn after each line to make a spiral pattern

colors = ['#FF007E', "#F85594", "#F61CAD", "#E640EF", "#F888E4"]
directions = [ # Create a list of directions and angles
    (90, 50),
    (45, 50),
]    
for color, (angle, distance) in zip(cycle(colors), directions[:]*2):
  t.color(color)
  t.right(angle)
  t.forward(distance)
  t.left(angle)
  t.forward(distance)
  t.left(angle)
  t.forward(distance)
  t.left(angle)
  t.forward(distance)
  t.left(angle)
  t.forward(distance)
turtle.done() # Don't forget the special way to end a turtle program. 