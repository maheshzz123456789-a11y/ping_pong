
from turtle import *
from paddle_1 import *
from ball import *
import time
from border import Border
from scoreboard import Scoreboard

screen = Screen()

screen.bgcolor("black")
screen.setup(width=900, height=700)
screen.title("Pong")
screen.tracer(0)

border = Border()

paddle_r = Paddle(350,0)
paddle_l = Paddle(-350,0)

screen.listen()
screen.onkeypress(paddle_r.go_up, "Up")
screen.onkeypress(paddle_r.go_down, "Down")
screen.onkeypress(paddle_l.go_up, "w")
screen.onkeypress(paddle_l.go_down, "s")



def start_game():
    game_is_on = True
    ball = Ball()
    scoreboard = Scoreboard()
    n = 0.1
    while game_is_on:
        time.sleep(n)
        ball.move()
        screen.update()
        if ball.ycor() > 280 or ball.ycor() < -280:
            ball.bounce_y()
        if paddle_r.distance(ball) < 50 and ball.xcor() > 320 or paddle_l.distance(ball) < 50 and ball.xcor() < -320:
            ball.bounce_x()
            n *= 0.9
        if ball.xcor() > 400 :
            ball.reset_position()
            scoreboard.l_score()
            n = 0.1
        elif ball.xcor() < -400 :
            ball.reset_position()
            scoreboard.r_score()
            n = 0.1
        if scoreboard.score_r == 5 :
            ball.color("white")
            ball.write(arg="you win", align="center", font=("Arial", 40, "bold"))
            game_is_on = False

        elif scoreboard.score_l == 5 :
            ball.color("white")
            ball.write(arg="you lose", align="center", font=("Arial", 40, "bold"))
            game_is_on = False


screen.onkey(start_game, "space")

screen.exitonclick()