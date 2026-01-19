from turtle import *
speed(0)
bgcolor = ("white")
colors = ("gold","sliver")
hideturtle()
for i in range(80):
    goto(0,0)
    color(colors[i%2])
    forward(7)
    left(3)
    circle(90)
    forward(7)
    right(4)
    done()