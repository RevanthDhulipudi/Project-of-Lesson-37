import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Smart Traffic Signal Simulator")

CAR_EVENT = pygame.USEREVENT + 1
SIGNAL_EVENT = pygame.USEREVENT + 2

road_color = pygame.Color("gray")
car_color = pygame.Color("blue")
red = pygame.Color("red")
green = pygame.Color("green")

signal_color = red


class Car(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((80, 40))
        self.image.fill(car_color)

        self.rect = self.image.get_rect()
        self.rect.x = 100
        self.rect.y = 250

        self.speed = 5

    def update(self):
        self.rect.move_ip(self.speed, 0)

        if self.rect.left <= 0 or self.rect.right >= 800:
            self.speed = -self.speed

            pygame.event.post(pygame.event.Event(CAR_EVENT))
            pygame.event.post(pygame.event.Event(SIGNAL_EVENT))


car = Car()

cars = pygame.sprite.Group()
cars.add(car)

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == CAR_EVENT:
            car_color = pygame.Color(
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255)
            )

            car.image.fill(car_color)

        if event.type == SIGNAL_EVENT:

            if signal_color == red:
                signal_color = green
            else:
                signal_color = red


    screen.fill(pygame.Color("white"))

    pygame.draw.rect(screen, road_color, (0, 200, 800, 150))

    for x in range(0, 800, 100):
        pygame.draw.rect(screen, pygame.Color("white"), (x, 270, 50, 5))

    pygame.draw.rect(screen, pygame.Color("black"), (650, 50, 60, 120))

    pygame.draw.circle(screen, signal_color, (680, 110), 20)

    cars.update()
    cars.draw(screen)

    pygame.display.update()

pygame.quit()