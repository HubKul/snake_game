import pygame, sys, random, time
from pygame.locals import *



pygame.init()
pygame.font.init()
pygame.display.set_caption("Snake")

HEIGHT_SCREEN = 1000
WIDTH_SCREEN = 1000
ROWS = 20
SIZE = WIDTH_SCREEN // ROWS
POL_PLANSZY = ROWS // 2
SNAKESTARTPOSx = (WIDTH_SCREEN // 2) - SIZE
SNAKESTARTPOSy = (HEIGHT_SCREEN // 2) - SIZE

FONTSIZE = WIDTH_SCREEN*0.06
FONT = pygame.font.SysFont('Arial', int(FONTSIZE))
SCREEN = pygame.display.set_mode([WIDTH_SCREEN,HEIGHT_SCREEN])
SCREEN_RECT = pygame.Surface.get_rect(SCREEN)

GREEN = (0,128,0,0)
RED = (255,0,0)
BLACK = (0,0,0,0)
WHITE = (255,255,255)
LIGHT_GRAY= (191, 191, 191)
BLACK_TEXT = (38, 38, 38)
BLUE = (112,146,190)

snakePos = [SNAKESTARTPOSx,SNAKESTARTPOSy]
snakeBody = [[SNAKESTARTPOSx,SNAKESTARTPOSy]]
snackPos = []
score=0
kierunek = "gora"

class Button:
        def __init__(self,a):
                self.font = FONT
                self.width = WIDTH_SCREEN * 0.25
                self.height = HEIGHT_SCREEN * 0.15
                self.button = pygame.Surface((self.width,self.height))
                self.button.fill(BLUE)
                self.screen = pygame.display.set_mode([WIDTH_SCREEN,HEIGHT_SCREEN])
                self.textPlay = self.font.render("Play", True, BLACK_TEXT)
                self.textHelp = self.font.render("Help", True, BLACK_TEXT)
                self.textExit = self.font.render("Exit", True, BLACK_TEXT)   
                self.TextRectPlay = self.textPlay.get_rect(center=(self.button.get_width()/2,self.button.get_height()/2))
                self.TextRectControl = self.textHelp.get_rect(center=(self.button.get_width()/2,self.button.get_height()/2))
                self.TextRectExit = self.textExit.get_rect(center=(self.button.get_width()/2,self.button.get_height()/2))
                self.a = a
        def reset(self):
                self.button.fill(BLUE) 
        def ButtonRectPlay(self):
                if self.a == 1:
                        self.button = pygame.Rect(0,0,0,0)
                else:
                        self.button = pygame.Rect((WIDTH_SCREEN-self.width)/2,(HEIGHT_SCREEN-self.height)*0.25,self.width,self.height)
                return self.button
        def ButtonRectControl(self):
                if self.a == 1:
                        self.button = pygame.Rect(0,0,0,0)
                else:
                        self.button = pygame.Rect((WIDTH_SCREEN-self.width)/2,(HEIGHT_SCREEN-self.height)*0.50,self.width,self.height)
                return self.button
        def ButtonRectExit(self):
                if self.a == 1:
                        self.button = pygame.Rect(0,0,0,0)
                else:
                        self.button = pygame.Rect((WIDTH_SCREEN-self.width)/2,(HEIGHT_SCREEN-self.height)*0.75,self.width,self.height)
                return self.button
        def addButton(self):
                self.button.blit(self.textPlay, self.TextRectPlay)
                self.screen.blit(self.button,((WIDTH_SCREEN-self.width)/2, (HEIGHT_SCREEN-self.height)*0.275))
                self.reset()
                self.button.blit(self.textHelp, self.TextRectControl)
                self.screen.blit(self.button,((WIDTH_SCREEN-self.width)/2, (HEIGHT_SCREEN-self.height)*0.525))
                self.reset()
                self.button.blit(self.textExit,self.TextRectExit)
                self.screen.blit(self.button,((WIDTH_SCREEN-self.width)/2,(HEIGHT_SCREEN-self.height)*0.775))
class Snake:
        def __init__(self):
                self.color = BLUE
        def drawSnake(self):
                for pos in snakeBody:
                        pygame.draw.rect(SCREEN,self.color,pygame.Rect(pos[0],pos[1],SIZE,SIZE))            
        def sterowanie(self,kierunek):
                if kierunek == "gora":
                        snakePos[1] -= SIZE
                        if snakePos[1] < 0:
                                gameover()              
                if kierunek == "dol":
                        snakePos[1] += SIZE
                        if snakePos[1] > HEIGHT_SCREEN:
                                gameover() 
                if kierunek == "lewo":
                        snakePos[0] -= SIZE
                        if snakePos[0] < 0:
                                gameover() 
                if kierunek == "prawo":
                        snakePos[0] += SIZE
                        if snakePos[0] > WIDTH_SCREEN:
                                gameover()  
        def snakeUpdate(self):
                global score
                snakeBody.insert(0,list(snakePos)) 
                if snakePos[0] == snackPos[0] and snakePos[1] == snackPos[1]:
                        score += 1
                        popped = [snackPos.pop(0) for item in list(snackPos)]
                        randomSnack()
                else:
                        snakeBody.pop()
def gameover():
           plansza()
           SCREEN.fill(LIGHT_GRAY)
           textGameover = FONT.render("Przegrales!", True, BLACK_TEXT)
           textWynik = FONT.render("Twój wynik: {0}".format(score), True, BLACK_TEXT)
           textGameoverRect = textGameover.get_rect(center=(SCREEN.get_width()/2,SCREEN.get_height()*0.4))
           textWynikRect = textWynik.get_rect(center=(SCREEN.get_width()/2,SCREEN.get_height()*0.5))
           SCREEN.blit(textGameover,textGameoverRect)
           SCREEN.blit(textWynik,textWynikRect)
           pygame.display.flip()
           time.sleep(2)
           pygame.quit()
           sys.exit()  
def randomSnack():
        global snackPos
        snackPos = [random.randrange(ROWS)*SIZE,random.randrange(ROWS)*SIZE]
def randomSnackDraw():
        pygame.draw.rect(SCREEN,RED,pygame.Rect(snackPos[0],snackPos[1],SIZE,SIZE))
def help():
        SCREEN.fill(LIGHT_GRAY)
        textSterowanieW = FONT.render("w - góra", True, BLACK_TEXT)
        textSterowanieS = FONT.render("s - dół", True, BLACK_TEXT)
        textSterowanieA = FONT.render("a - lewo", True, BLACK_TEXT)
        textSterowanieD = FONT.render("d - prawo", True, BLACK_TEXT)
        textSterowanieExit = FONT.render("spacja - pauza/cofanie w menu.", True, BLACK_TEXT)
        SCREEN.blit(textSterowanieW, textSterowanieW.get_rect(center=(SCREEN.get_width()/2,SCREEN.get_height()*0.2)))
        SCREEN.blit(textSterowanieS, textSterowanieS.get_rect(center=(SCREEN.get_width()/2,SCREEN.get_height()*0.3)))  
        SCREEN.blit(textSterowanieA, textSterowanieA.get_rect(center=(SCREEN.get_width()/2,SCREEN.get_height()*0.4)))  
        SCREEN.blit(textSterowanieD, textSterowanieD.get_rect(center=(SCREEN.get_width()/2,SCREEN.get_height()*0.5)))
        SCREEN.blit(textSterowanieExit, textSterowanieExit.get_rect(center=(SCREEN.get_width()/2,SCREEN.get_height()*0.6)))     
        pygame.display.update()                                  
def plansza():
        SCREEN.fill(LIGHT_GRAY)
        s = Snake()
        s.snakeUpdate()
        s.drawSnake()
        randomSnackDraw()
        size = WIDTH_SCREEN // ROWS
        
        x = 0
        y = 0 
        for i in range(ROWS):
                x += size
                y += size

                pygame.draw.line(SCREEN, WHITE, (x,0), (x,WIDTH_SCREEN))
                pygame.draw.line(SCREEN, WHITE, (0,y), (WIDTH_SCREEN,y))   
def main():
        fontsize = WIDTH_SCREEN*0.12
        fontHeading = pygame.font.SysFont('Arial', int(fontsize))
        textHeading = fontHeading.render("S  N  A  K  E", True, BLACK_TEXT)
        textHeadingRect = textHeading.get_rect(center=(SCREEN.get_width()/2,SCREEN.get_height()*0.1))
        clock = pygame.time.Clock()
        framerate = 60
        randomSnack()
        b = Button(a=0)
        s = Snake()
        SCREEN.fill(LIGHT_GRAY)
        SCREEN.blit(textHeading,textHeadingRect)
        b.addButton()
        launch_control = 0
        global kierunek
        while True:    
                pygame.time.delay(100)
                clock.tick(framerate) 
                for event in pygame.event.get():
                        if event.type == QUIT or event.type == KEYDOWN and event.key == K_ESCAPE:
                                pygame.quit()
                                sys.exit() 
                        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                                if b.ButtonRectPlay().collidepoint(event.pos):
                                        b = Button(a=1)
                                        launch_control = 1
                                        plansza()
                                if b.ButtonRectControl().collidepoint(event.pos):
                                        b = Button(a=1)
                                        help()
                                if b.ButtonRectExit().collidepoint(event.pos):
                                        pygame.quit()
                                        sys.exit()
                        if event.type == KEYDOWN and event.key == K_SPACE:
                                                main()
                if launch_control == 1:
                        s.sterowanie(kierunek)
                        plansza()
                keys = pygame.key.get_pressed()        
                if keys[pygame.K_w]:
                        kierunek = "gora"
                        s.sterowanie(kierunek)
                if keys[pygame.K_s]:
                        kierunek = "dol"
                        s.sterowanie(kierunek)
                if keys[pygame.K_a]:
                        kierunek = "lewo"
                        s.sterowanie(kierunek)
                if keys[pygame.K_d]:
                        kierunek = "prawo"
                        s.sterowanie(kierunek)
                    
                for cube in snakeBody[1:]:
                        if snakePos[0] == cube[0] and snakePos[1] == cube[1]:
                                gameover()
                pygame.display.flip()        
main()
