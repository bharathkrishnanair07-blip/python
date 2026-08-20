import turtle
def draw_petal(t:{cirlce,angle},radius,angle):
   for _ in range(2):
       t.circle(radius, angle)
       t.left(180-angle)
def draw_circle(petal, radius: int = 100, angle: int = 60):
    wn = turtle.Screen()
    wn.bgcolor("white")
    t = turtle.Turtle()
    t.color("orange")
    t.speed(0)
    for _ in range(petal):
        draw_petal(t, radius, angle)
        t.left(360/petal)
    t.hideturtle()
    wn.mainloop()
draw_circle(petal=12)