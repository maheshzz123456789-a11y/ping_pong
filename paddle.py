from turtle import *

STARTING_POSITION = [(380, -20), (380, 0), (380,20)]
STARTING_POSITION1 = [(-380, -20), (-380, 0), (-380,20)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.shapesize(stretch_len=1, stretch_wid=5)
        self.goto(-350,0)





