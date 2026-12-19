from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.penup()
        self.hideturtle()
        self.update_score()

    def update_score(self):
        self.clear()
        self.goto(x=-220, y=260)
        self.write(f"LEVEL: {self.level}", align='center', font=FONT)

    def level_up(self):
        self.level += 1
        self.update_score()

    def lost_game(self):
        self.home()
        self.write("GAME OVER", align='center', font=FONT)
