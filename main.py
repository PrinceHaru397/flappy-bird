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
        pygame.draw.circle(screen, "yellow", (self.x, int(self.y)), 20)
    def get_rect(self):
        return pygame.Rect(self.x - 20, self.y - 20, 40, 40)

class pipe:
    def __init__(self):
        self.x = WIDTH
        self.gap = 180
        self.top_height = random.randint(100, 350)
        self.speed = 4
        self.score = False
    def move(self):
        self.x-=self.speed
    def draw(self):
        bottom_y = self.top_height + self.gap
        pygame.draw.rect(screen, "green", (self.x, 0, 60, self.top_height))
        pygame.draw.rect(screen, "green", (self.x, bottom_y, 60, HEIGHT-bottom_y))
    def get_rects(self):
        bottom_y = self.top_height + self.gap
        top_rect = pygame.Rect(self.x, 0, 60, self.top_height)
        bottom_rect = pygame.Rect(self.x, bottom_y, 60, HEIGHT-bottom_y)
        return top_rect, bottom_rect
    
bird = bird()
pipes = []
score = 0
game_over = False
running = True
while running:
    screen.fill(("skyblue"))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if game_over == False:
        bird.move()
        bird.draw()
    if len(pipes) == 0 or pipes[-1].x < 300:
        pipes.append(pipe())
    for pipe in pipes:
        pipe.move()
        pipe.draw()
        top_pipe, bottom_pipe = pipe.get_rects
        if bird.get_rect().colliderect(top_pipe):
            game_over = True
        if bird.get_rect().colliderect(bottom_pipe):
            game_over = True
        pipes = [pipe for pipe in pipes if pipe.x > -60]
    if bird.y > HEIGHT or bird.y < 0:
        game_over = True
    pygame.display.update()
    clock.tick(60)
pygame.quit()