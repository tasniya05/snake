import pygame 
import random


class Game():
    def __init__(self):
        pygame.init()

        self.square = 50
        self.screenW = self.square * 20
        self.screenH = self.square * 16

        self.screen = pygame.display.set_mode((self.screenW,self.screenH))
        clock = pygame.time.Clock()
        run = True 

        self.circlex = 75
        self.circley = 75
        self.bodyParts = []
        self.anApple = True

        self.apples = 1
        
        
        while run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False

            self.screen.fill("#15E775")
          
            self.drawBoard()
            self.controls()
            self.snake()
            self.death()

            pygame.display.flip()

            clock.tick(10)
        
        pygame.quit()

    def snake(self):
        #for i in range (2):
        circle = pygame.draw.circle(self.screen,("#1A93E5"),(self.circlex,self.circley),25)

    def controls(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.circley = self.circley - self.square
    
        elif keys[pygame.K_DOWN]:
            self.circley = self.circley + self.square

        elif keys[pygame.K_RIGHT]:
            self.circlex = self.circlex + self.square
      
        elif keys[pygame.K_LEFT]:
            self.circlex = self.circlex - self.square
    
    def death(self):
        if self.circlex < 0 or self.circlex >1000:
            print("dead")
        if self.circley < 0 or self.circley >800:
            print("dead")
                   
    def drawBoard(self):
        i = 1
        for y in range(0, 16, 1):
            for x in range(0, 20, 2):
                if y % 2 == 0:
                    x = x+1
                square = pygame.Rect(x*50, y*50, self.square, self.square)
                pygame.draw.rect(self.screen, "#59EE68", square)
     

    def drawApples(self):
        
        randomx = random.randint(0, 20)
        randomy = random.randint(0,16)
        apple = pygame.draw.circle(self.screen,((255,0,0)),(randomx*25, randomy*25), 20)
       

    def update(self):
        if self.anApple:
            self.drawApples()

    

Game()
