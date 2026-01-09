from turtle import *
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score_l = 0
        self.score_r = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.update()

    def update(self):
        self.clear()
        self.goto(-200,200)
        self.write(arg=f"{self.score_l}", align='center', font=('courier', 80, 'normal'))
        self.goto(200, 200)
        self.write(arg=f"{self.score_r}", align='center', font=('courier', 80, 'normal'))

    def r_score(self):
        self.score_r += 1
        self.update()

    def l_score(self):
        self.score_l += 1
        self.update()
