import turtle

ekran=turtle.Screen()


turtle.bgcolor("blue")

kalem=turtle.Turtle()
kalem.pensize(10)
kalem.color("yellow")
for elma in range(30):
    for i in range(10):
        kalem.speed(100)
        kalem.forward(100)
        kalem.right(36)
    kalem.right(36)




turtle.done()

