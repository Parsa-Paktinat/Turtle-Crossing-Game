import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkeypress(fun=player.move_forward, key='Up')
screen.onkeypress(fun=player.move_forward, key='w')

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.generate_new_car()
    car_manager.delete_old_cars()
    car_manager.move_cars()

    if player.check_win():
        car_manager.next_level()
        player.back_to_button()
        scoreboard.level_up()
        time.sleep(1)

    for car in car_manager.cars:
        if player.check_collision(car):
            game_is_on = False
            scoreboard.lost_game()

screen.exitonclick()
