from turtle import *
class Line(Turtle):
    def __init__(self):
        super().__init__()

        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(0, 300)
        self.setheading(270)
        self.pensize(5)
    def line(self):
        for i in range(600 // 20):
            if i % 2 == 0:
                self.pendown()
                self.forward(20)
            else:
                self.penup()
                self.forward(20)

