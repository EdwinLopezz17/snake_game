import pygame
from pygame.math import Vector2
import random

pygame.init()

ALTO = 200
ANCHO = 200
SIZE = 10

WIN = pygame.display.set_mode((ANCHO, ALTO))
SCORE_TEXT = pygame.font.SysFont("Russo One", 15)
score = 0

class Snake:
    def __init__(self):
        self.body = [Vector2(SIZE,SIZE*1),Vector2(SIZE,SIZE*2),Vector2(SIZE,SIZE*3)]
        self.direction_up = Vector2(0,SIZE*-1)
        self.direction_down = Vector2(0,SIZE)
        self.direction_left = Vector2(SIZE,0)
        self.direction_right = Vector2(SIZE*-1,0)

        self.direction = self.direction_left
        self.add = False
    
    def draw(self):
        for block in self.body:
            pygame.draw.rect(WIN,(0,255,0),(block.x,block.y,SIZE,SIZE))

    def move(self):
        if self.add == True:
            self.body.insert(0, self.body[0] + self.direction)
            self.add = False
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy

    def move_up(self):
        if self.direction == self.direction_down: 
            return
        
        self.direction = self.direction_up
        
    def move_down(self):
        if self.direction == self.direction_up: 
            return

        self.direction = self.direction_down
        

    def move_left(self):
        if self.direction == self.direction_right: 
            return

        self.direction = self.direction_left

    def move_right(self):
        if self.direction == self.direction_left: 
            return

        self.direction = self.direction_right

    def die (self):
        if self.body[0].x >= ANCHO or self.body[0].y >= ALTO or self.body[0].x <= SIZE*-1 or self.body[0].y <= SIZE*-1:
            return True
        
        for block in self.body[1:]:
            if self.body[0] == block:
                return True
        
        return False
    
class Apple:
    def __init__(self):
        self.generate()

    def generate(self):
        self.x = random.randrange(0, int(ANCHO/SIZE))
        self.y = random.randrange(0, int(ALTO/SIZE))
        self.pos = Vector2(self.x*10, self.y*10)

    def draw(self):
        pygame.draw.rect(WIN,(255,0,0),(self.pos.x,self.pos.y,10,10))


def check_colision(apple:Apple, snake:Snake):
    for block in snake.body:
        if block.x == apple.pos.x and block.y == apple.pos.y:
            return True

    return False

def main():

    score = 0
    snake = Snake()
    apple = Apple()
    fps = pygame.time.Clock()

    while True:
        fps.tick(10)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    snake.move_up()

                if event.key == pygame.K_s:
                    snake.move_down()

                if event.key == pygame.K_d:
                    snake.move_left()

                if event.key == pygame.K_a:
                    snake.move_right()



        WIN.fill((0,0,0))
        snake.draw()
        snake.move()

        apple.draw()
        
        if(check_colision(apple, snake)):
            score += 1
            snake.add = True
            apple.generate()
            while check_colision(apple, snake):
                apple.generate()

        text = SCORE_TEXT.render(f"Score: {score}", 1, (255, 255, 255))
        WIN.blit(text,(ANCHO - text.get_width() - 10, 10))
        pygame.display.update()

        if (snake.die()):
            quit()

main()


