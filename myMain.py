from turtle import Screen, Turtle
import time



from snake import Snake
from direction import Direction
from snake_food import Food
from scoreboard import Scoreboard

# --- Écran ---
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)


def create_writer(y):
    """Crée un turtle invisible qui sert uniquement à écrire."""
    writer = Turtle()
    writer.hideturtle()
    writer.penup()
    writer.color("white")
    writer.goto(0, y)
    return writer


score_writer = create_writer(260)   # score en haut
message = create_writer(0)          # GAME OVER au centre

# --- Objets du jeu ---
my_snake = Snake()
initial_length = len(my_snake.segments)
food = Food()
scoreboard = Scoreboard()

# Nom demandé une seule fois
player_name = screen.textinput("Score", "Entre ton nom :") or "Joueur"

# --- Touches (après textinput, qui prend le focus) ---
direction_up = Direction("up")
direction_down = Direction("down")
direction_left = Direction("left")
direction_right = Direction("right")

screen.listen()
screen.onkey(lambda: my_snake.set_direction(direction_up), "Up")
screen.onkey(lambda: my_snake.set_direction(direction_down), "Down")
screen.onkey(lambda: my_snake.set_direction(direction_left), "Left")
screen.onkey(lambda: my_snake.set_direction(direction_right), "Right")


# --- Fonctions ---
def get_current_score():
    return len(my_snake.segments) - initial_length


def show_score():
    score_writer.clear()
    score_writer.write(f"{player_name} : {get_current_score()} {scoreboard.max_score()[0]} : {scoreboard.max_score()[1]}",
                       align="center", font=("Arial", 16, "normal"))



def grow():
    segment = Turtle("square")
    segment.color("green")
    segment.penup()
    segment.goto(my_snake.segments[-1].position())
    my_snake.segments.append(segment)


def check_collision():
    # Bords de l'écran
    head_x = my_snake.head.xcor()
    head_y = my_snake.head.ycor()
    if head_x < -280 or head_x > 280 or head_y < -280 or head_y > 280:
        return True

    # Corps du serpent
    for segment in my_snake.segments[1:]:
        if my_snake.head.distance(segment) < 10:
            return True

    return False


def check_food_collision():
    if my_snake.head.distance(food) < 15:
        food.refresh()
        return True
    return False




def game_over():
    global my_snake
    scoreboard.add_score(player_name, get_current_score())

    message.write("GAME OVER", align="center", font=("Arial", 24, "bold"))
    screen.update()
    time.sleep(2)
    message.clear()

    # Cache l'ancien serpent et en crée un nouveau
    for segment in my_snake.segments:
        segment.hideturtle()
    my_snake = Snake()
    show_score()



# --- Boucle principale ---
show_score()

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    my_snake.move()

    if check_food_collision():
        grow()
        show_score()

    if check_collision():
        game_over()



