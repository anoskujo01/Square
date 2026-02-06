import turtle
screen = turtle.Screen()
t = turtle.Turtle()
t.shape("turtle")
t.color("blue")
t.speed(2) 
for i in range(4):
    t.forward(100)  
    t.left(90)    
screen.exitonclick()