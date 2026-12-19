from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:
    def __init__(self):
        self.cars = []
        self.speed = STARTING_MOVE_DISTANCE

    def move_cars(self):
        for car in self.cars:
            car.forward(self.speed)

    def generate_new_car(self):
        random_num = random.randint(1, 6)
        if random_num == 1:
            new_car = Turtle("square")
            new_car.left(180)
            new_car.penup()
            new_car.shapesize(stretch_len=2, stretch_wid=1)
            new_car.color(random.choice(COLORS))
            new_car.goto(300, random.randint(-250, 250))
            self.cars.append(new_car)

    def delete_old_cars(self):
        for car in self.cars:
            if car.xcor() < -330:
                car.clear()
                self.cars.remove(car)

    def next_level(self):
        self.speed += MOVE_INCREMENT