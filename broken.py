import pygame
import random

BLOCK_SIZE = 50
WIDTH = BLOCK_SIZE *20 
HEIGHT = BLOCK_SIZE *16 
SCREEN = pygame.display.set_mode((WIDTH,HEIGHT))

run = True
clock = pygame.time.Clock()

def drawBoard():
    i = 1
    for y in range(0, 16, 1):
        for x in range(0, 20, 2):
            if y % 2 == 0:
                x = x+1
            square = pygame.Rect(x*BLOCK_SIZE, y*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            pygame.draw.rect(SCREEN, "#59EE68", square)
            
class Snake:
    def __init__(self):
        self.x, self.y = BLOCK_SIZE, HEIGHT/2
        self.xdir = 0
        self.ydir = 0
        self.head = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.body = [pygame.Rect(self.x-BLOCK_SIZE, self.y, BLOCK_SIZE, BLOCK_SIZE)]
        self.dead = False
        
     
    def update(self):
        
        for square in self.body:
            # checking for death
            if self.head.x == square.x and self.head.y == square.y:
                self.dead = True
        
        if self.head.x not in range(0, WIDTH) or self.head.y not in range(0, HEIGHT):
            self.dead = True
        
        # movement and body following the head
        self.body.append(self.head)
        for i in range(len(self.body)-1):
            self.body[i].x, self.body[i].y = self.body[i+1].x, self.body[i+1].y
            self.head.x += self.xdir * BLOCK_SIZE
            self.head.y += self.ydir * BLOCK_SIZE
        self.body.remove(self.head)

class Apple:
    def __init__(self):
        self.x = int(random.randint(0, WIDTH)/BLOCK_SIZE) * BLOCK_SIZE
        self.y = int(random.randint(0, HEIGHT)/BLOCK_SIZE) * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
    
    def drawApple(self):
        pygame.draw.rect(SCREEN, (255,0,0), self.rect)
    

snake = Snake()   
apple = Apple()     

while run:
    clock.tick(5)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                snake.ydir = 1
                snake.xdir = 0
            elif event.key == pygame.K_UP:
                snake.ydir = -1
                snake.xdir = 0
            elif event.key == pygame.K_RIGHT:
                snake.ydir = 0
                snake.xdir = 1
            elif event.key == pygame.K_LEFT:
                snake.ydir = 0
                snake.xdir = -1
                
  
      
    SCREEN.fill("#15E775")
    drawBoard()
    snake.update() 
    apple.drawApple()
    
    if snake.head.colliderect(apple):
        snake.body.append(pygame.Rect(snake.head.x, snake.head.y, BLOCK_SIZE, BLOCK_SIZE))
        apple = Apple()

    pygame.draw.rect(SCREEN, "green", snake.head)

    for square in snake.body:
        pygame.draw.rect(SCREEN, "green", square)

    if snake.head.colliderect(apple):
        snake.body.append(pygame.Rect(square.x, square.y, BLOCK_SIZE, BLOCK_SIZE))
        apple = Apple()

    pygame.display.update()