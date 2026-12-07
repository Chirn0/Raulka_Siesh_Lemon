import turtle
colors = ["red" , "yellow" , "green" , "blue" , "orange" , "purple"]
window = turtle.Screen()
window.title("rubin")
turtle.shape("turtle")
turtle.bgcolor("black")
turtle.speed(100)
turtle.pencolor("white")
for i in range(360):
turtle.pencolor(colors[i%6])
turtle.width(i/100+1)
turtle.forward(i)
turtle.left(59)
window.exitonclick()