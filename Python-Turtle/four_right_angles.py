import turtle
import math
bob = turtle.Turtle()

bob.shape('turtle')

colour_index = 0
colours = ['red', 'orange', 'yellow', 'green']

for trangle in range(4):
    colour_chosen = colours[colour_index]
    bob.color(colour_chosen)

#for bottom side            
    bob.forward(100)
    bob.left(90)
    #up side
    bob.forward(100)
    bob.left(135)
    #hypotenuse
    bob.forward(100 * math.sqrt(2))
    bob.left(135)
    
    
    colour_index += 1
        
    bob.penup()
    bob.goto(bob.xcor() - 10, bob.ycor() + 10)
    bob.pendown()
        