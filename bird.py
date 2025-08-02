from turtle import Turtle
import random
COLORS = ["DeepPink4", "goldenrod1", "HotPink2", "sienna2"]

class Bird():
    def __init__(self):
        self.bird = []
        self.create_bird()
        self.velocity = 0

        

    def create_bird(self):
        new_bird = Turtle("square")
        new_bird.color(random.choice(COLORS))
        new_bird.penup()
        new_bird.goto(-400, 0)   
        self.bird.append(new_bird)

    def fly(self):
        self.velocity = -7  
        new_y = self.bird[0].ycor() + 10
        self.bird[0].goto(-400, new_y)

    def fall(self):
        self.velocity += 0.5  
        new_y = self.bird[0].ycor() - self.velocity
        self.bird[0].goto(-400, new_y)


