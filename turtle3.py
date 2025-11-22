import turtle
t=turtle.Turtle()
s=turtle.Screen()
s.bgcolor("violet")
t.speed("fastest")
t.hideturtle()
colors=["gold","yellow","cyan","light blue"]
for x in range(200):
      t.pencolor(colors[x % len(colors)])
      t.width(1)
      t.forward(x * -1)
      t.left(50)
sc=turtle.Screen()
sc.bgcolor("Orange")
sc.setup(600,800)
board=turtle.Turtle()
board.speed("fastest")
for i in range(4):
    board.forward(100)
    board.left(90)

turtle.done()