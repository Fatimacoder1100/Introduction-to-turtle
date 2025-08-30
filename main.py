import turtle

turtle.Screen().bgcolor("Green")
turtle.Screen().setup(300,400)
polygen = turtle.Turtle()
#variables
num_sides = 6
length = 70
angle = 360/num_sides
#For loop
for i in range(num_sides):
    polygen.forward(length)
    polygen.right(angle)

turtle.done()