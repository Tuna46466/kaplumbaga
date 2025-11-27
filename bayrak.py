import turtle

ekran=turtle.Screen()

turtle.bgcolor("red")

kalem=turtle.Turtle()
kalem.color("white")
kalem.pensize(5)
kalem.left(5)
kalem.begin_fill()
for i in range(5):
    kalem.forward(100)
    kalem.right(144)
    kalem.speed(8)
kalem.end_fill()


kalem.begin_fill()
kalem.up()
kalem.goto(52,-26)
kalem.down()
kalem.begin_fill()
kalem.circle(16)
kalem.end_fill()

kalem.up()
kalem.goto(-220,-130)
kalem.down()
kalem.begin_fill()
kalem.circle(160)
kalem.end_fill()

kalem.color("red")
kalem.up()
kalem.goto(-190,-110)
kalem.down()
kalem.begin_fill()
kalem.circle(140)
kalem.end_fill()

ekran.title("ŞANLI BAYRAK")


turtle.done()