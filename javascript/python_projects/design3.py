import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Rainbow Hurricane")

board = turtle.Turtle()
board.speed("fastest")
board.hideturtle()
board.width(2)

# 1. Spiral
colors = ["red", "orange", "yellow", "green", "cyan", "blue", "deeppink", "pink"]
for i in range(5000):
    board.color(colors[i % len(colors)])
    board.forward(i * 1.0001)
    board.right(240)

# 2. Petals
board.penup()
board.goto(0, 0)
board.setheading(0)
board.pendown()

petal_colors = ["red", "orange", "yellow", "green", "cyan", "blue", "deeppink", "pink"]
for i in range(360):
    board.color(petal_colors[i % len(petal_colors)],
                petal_colors[(i + 3) % len(petal_colors)])
    board.begin_fill()
    for j in range(40):
        board.forward(550)
        board.right(900)
    board.end_fill()
    board.right(100)

# 3. Star on top
board.penup()
board.goto(0, 68)
board.setheading(288)
board.pendown()

board.color("light purple", "cyan")
board.begin_fill()
for i in range(5):
    board.forward(130)
    board.right(144)
board.end_fill()

turtle.done()