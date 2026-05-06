import turtle as t
import math 
import numpy as np

xsum = 0
ysum = 0
s = 360 # large triangle sidelength
n = 2 # number of triangle layers, 1 large triangle: n = 1, 4 triangles: n = 2
coordlist = []
xlist = []
ylist = []


#starting point, centers the triangle
t.penup()
t.right(150)
t.forward(s / (2 * math.cos(math.radians(30))))
t.right(210) 
t.speed(99999999)
#Draws outer triangle
t.pendown()
for i in range(3):
    t.forward(s)
    t.left(120)
t.penup()

tri_height = s * math.cos(math.radians(30))

def draw_triangle(side_length):

    t.pendown()
    t.setheading(60)
    x,_ = t.position()
    _,y = t.position()
    xlist.append(round(x, 3))
    ylist.append(round(y, 3))

    for i in range(3):
        t.forward(side_length)
        t.left(120)
    t.penup()


t.goto(
    0,
    ((tri_height) - ((4/3) * tri_height))
)
draw_triangle(s/2)



def recursive_triangular_formation(point, size):
    a = point
    b = size 

    t.goto(
        xlist[a] - s/b,
        ylist[a]
    )
    draw_triangle(s/b)

    t.goto(
        xlist[a] + s/b,
        ylist[a]
    )
    draw_triangle(s/b)

    t.goto(
        xlist[a],
        ylist[a] + tri_height/(b/2)
    )
    draw_triangle(s/b)


numberslist = [1]
num_layers = 4 # change this value to change the number of layers
for i in range(num_layers):
    numberslist.append(numberslist[len(numberslist) - 1] * 3)



alpha = 0
beta = 4
charlie = 0
 

while num_layers > 0:
    for i in range(numberslist[charlie]):
        recursive_triangular_formation(alpha, beta)
        alpha += 1
    beta *= 2
    charlie += 1
    num_layers -= 1

t.goto(999,999)
t.done()
