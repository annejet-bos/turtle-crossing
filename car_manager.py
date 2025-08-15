from turtle import Turtle
import random


COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10




class CarManager():

    def __init__(self):
        self.all_cars = []
        self.speed_level = 0

    def add_car(self):
        random_chance = random.randint(1, 6)
        if random_chance == 1:
            new_car = Turtle('square')
            new_car.penup()
            new_car.setheading(180)
            random_y = random.randint(-250, 250)
            new_car.goto(300, random_y)
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            random_color = random.choice(COLORS)
            new_car.color(random_color)
            self.all_cars.append(new_car)


    def move_cars(self):
        for car in self.all_cars:
            car.forward(STARTING_MOVE_DISTANCE + self.speed_level*MOVE_INCREMENT)


    def increase_speed(self):
        self.speed_level += 1
