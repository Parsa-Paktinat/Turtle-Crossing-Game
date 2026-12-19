from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

MIN_DISTANCE_WITH_CAR = 20


class Player(Turtle):
    def __init__(self):
        super().__init__("turtle")
        self.penup()
        self.left(90)
        # self.setheading(90) | 90=north
        self.back_to_button()

    def move_forward(self):
        self.forward(MOVE_DISTANCE)

    def check_collision(self, car):
        if self.distance(car) < MIN_DISTANCE_WITH_CAR:
            return True
        return False

    def check_win(self):
        if self.ycor() >= FINISH_LINE_Y:
            return True
        return False

    def back_to_button(self):
        self.goto(STARTING_POSITION)
