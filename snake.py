import turtle

MOVE_DISTANCE = 20


class Snake:
    def __init__(self):
        self.current_direction = (1, 0)
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for i in range(3):
            segment = turtle.Turtle()
            segment.shape("square")
            segment.color("green")
            segment.penup()
            segment.goto(-20 * i, 0)
            self.segments.append(segment)

        # Couleur de la tête du serpent
        self.segments[0].color("lime")

    def move(self):
        # Déplace chaque segment à la position de celui qui le précède
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)

        # Fait avancer la tête selon (dx, dy)
        dx, dy = self.current_direction
        new_head_x = self.head.xcor() + dx * MOVE_DISTANCE
        new_head_y = self.head.ycor() + dy * MOVE_DISTANCE
        self.head.goto(new_head_x, new_head_y)

    def set_direction(self, new_direction):
        dx, dy = new_direction.direction()
        cur_dx, cur_dy = self.current_direction

        # Empêche les demi-tours à 180 degrés
        if (dx, dy) != (-cur_dx, -cur_dy):
            self.current_direction = (dx, dy)