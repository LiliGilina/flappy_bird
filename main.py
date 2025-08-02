from turtle import Screen, Turtle
from bird import Bird
from pipes import Pipes
import time

score = -1
last_score_time = 0

screen = Screen()
screen.setup(height=500, width=1000)
screen.bgcolor("DeepSkyBlue4")
screen.title("flappy bird")
screen.tracer(0)

game_start_label = Turtle()
game_start_label.hideturtle()
game_start_label.color("white")
game_start_label.write("Press Space to start", align="center", font=("Arial", 24, "bold"))


bird = Bird()
screen.update()

game_started = False

def fly_away():
    global game_started, truba, score, start
    if not game_started:
        game_start_label.clear()  
        last_score_time = time.time() 
        show_score()
        game_started = True
        truba = Pipes()
        screen.update()
        gravity()
        move_world() 
    bird.fly()
    screen.update()

screen.listen()
screen.onkey(fly_away, "space")

def gravity():
    if game_started:  
        bird.fall()  
        check_pipe_score()
        if collision():
            game_over()
            return
        screen.update()
    screen.ontimer(gravity, 15) 
    

def move_world():
    global truba
    if game_started:
        truba.move_pipes()
        screen.update()
    screen.ontimer(move_world, 30)

def collision():
    bird_y = bird.bird[0].ycor()
    bird_x = bird.bird[0].xcor()
    
    if bird_y > 240 or bird_y < -250: 
        return True
    
    for pipe in truba.pipes:
        pipe_x = pipe.xcor()
        pipe_y = pipe.ycor()
        
        if abs(bird_x - pipe_x) < 20:  
            if abs(bird_y - pipe_y) < 50: 
                return True
    
    return False

def check_pipe_score():
    global score, last_score_time
    current_time = time.time()
    
    if  game_started and current_time - last_score_time >= 2.9:
        score += 1
        last_score_time = current_time
        show_score()
    if collision():
        return

def show_score():
    game_start_label.clear()
    game_start_label.goto(-480, 200)
    game_start_label.write(f"Score: {score}", font=("Arial", 16, "bold"))

    

def game_over():
    game_over_label = Turtle()
    game_over_label.hideturtle()
    game_over_label.color("white")
    game_over_label.write("GAME OVER", align="center", font=("Arial", 20, "bold"))





screen.mainloop()