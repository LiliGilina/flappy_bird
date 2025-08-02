from turtle import Turtle
import random

class Pipes():

    def __init__(self):
        self.pipes = []
        self.create_pipes()

    def create_pipes(self):
        for i in range(-200, 500, 200):
            a = random.choice(range(-100, 100, 50))
            for j in [x for x in range(-300, 300, 50) if x != a and x!=a+50 and x!=a-50 ]:
                pipe = Turtle("square")
                pipe.shapesize(stretch_wid=3, stretch_len=3)
                pipe.color("SeaGreen4")
                pipe.penup()
                pipe.goto(i, j)   
                self.pipes.append(pipe)

    def move_pipes(self):
        pipes_to_remove = []
        
        for pipe in self.pipes:
            current_x = pipe.xcor()
            new_x = current_x - 3  
            pipe.goto(new_x, pipe.ycor())
            
            if new_x < -520:
                pipes_to_remove.append(pipe)
        
        for pipe in pipes_to_remove:
            pipe.hideturtle()
            pipe.clear()
            self.pipes.remove(pipe)
        
        if self.pipes:
            rightmost_x = max(pipe.xcor() for pipe in self.pipes)
            if rightmost_x < 300:  
                self.create_new_pipe_column()

    def create_new_pipe_column(self):
        x_pos = 500  
        gap_center = random.randint(-100, 100)
        gap_size = 150
        
        for y in range(gap_center + gap_size//2, 250, 20):
            pipe = Turtle("square")
            pipe.shapesize(stretch_wid=1, stretch_len=3)  
            pipe.color("SeaGreen4")
            pipe.penup()
            pipe.goto(x_pos, y)
            self.pipes.append(pipe)
        
        for y in range(-250, gap_center - gap_size//2, 20):
            pipe = Turtle("square")
            pipe.shapesize(stretch_wid=1, stretch_len=3)  
            pipe.color("SeaGreen4")
            pipe.penup()
            pipe.goto(x_pos, y)
            self.pipes.append(pipe)








