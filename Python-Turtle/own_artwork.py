import turtle
bob = turtle.Turtle()
bob.shape('turtle')
colours = ['red', 'orange', 'yellow', 'green', 'blue', 'purple', 'pink', 'red', 'orange', 'yellow', 'green', 'blue', 'purple', 'pink']
color_index = 0

for i in range(12):
    color_chosen = colours[color_index]
    for side in range(2):    
        bob.forward(44)
        bob.left(80)
        bob.color(color_chosen)
    
    color_index += 1
    
