import pygame
import random
pygame.init()
WIDTH = 600
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 40)
class bird:
    def __init__(self):
        self.x = 100
        self.y = 300
        self.width = 40
        self.height = 40
        self.velocity = 0
    def jump(self):
        self.velocity = -8
    def move(self):
        self.velocity += 0.4
        self.y = self.y + self.velocity
    def draw(self):
       def draw(self):
        pygame.draw.circle(screen, "yellow", (self.x, int(self.y)), 20)
    def get_rect(self):
        return pygame.Rect(self.x - 20, self.y - 20, 40, 40)
    
bird = bird()
running = True
while running:
    screen.fill("skyblue")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False