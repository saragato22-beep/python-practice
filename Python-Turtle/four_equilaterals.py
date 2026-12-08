import turtle
bob = turtle.Turtle()

bob.shape('turtle')

size = 60

for trangle in range(4):
    for side in range(3):    
        bob.forward(size)
        bob.left(120)
    
    size += 30
    
