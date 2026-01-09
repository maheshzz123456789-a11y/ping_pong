from turtle import Turtle
class Border(Turtle):
    def __init__(self):
        Turtle.__init__(self)
        self.shape("square")
        self.hideturtle()
        self.shapesize(stretch_wid=0.5, stretch_len=1)
        self.penup()
        self.goto(410,310)
        self.color("white")
        self.pendown()
        self.setheading(270)
        self.forward(620)
        self.setheading(180)
        self.forward(820)
        self.setheading(90)
        self.forward(620)
        self.setheading(0)
        self.forward(820)
