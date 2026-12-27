import pygame
import random
import requests
from io import BytesIO

SCREEN_WIDTH, SCREEN_HEIGHT = 500, 400
MOVEMENT_SPEED = 5
FONT_SIZE = 72

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sprite Collision")

image_url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS3PmtHx9iq1eo1Gu7zSL2pR7rYpTl6uu0STdXfG3vYPQ&s=10"

response = requests.get(image_url, timeout= 10)
response.raise_for_status()

backgroung_image = pygame.image.load(
    BytesIO(response.content)
)

backgroung_image = pygame.transform.scale(
    background_image, (SCREEN_WIDTH, SCREEN_HEIGHT)
)

font = pygame.font.SysFont("Times New Roman",FONT_SIZE)

class Sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width)
        super().__init__()

        self.image = pygame.Surface([width, height])
        self.image.fill(color)

        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):

        