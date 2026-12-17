from pygame import *
import pygame
from random import randint
import time

display.set_caption('Mi primer juego')
window = display.set_mode((900, 600))
back = (0, 255, 175)
window.fill(back)

'''pic = transform.scale(image.load('PEChtml/SS.png'), (900, 600))
run = True
while run:
    window.blit(pic, (0, 0))
    for i in event.get():
        time.delay(50)
        if i.type == QUIT:
            run = False
    display.update()'''

pygame.init()

# Ventana
back = (200, 255, 255)
mw = pygame.display.set_mode((500, 500))
mw.fill(back)
clock = pygame.time.Clock()

# Colores
RED = (255, 0, 0)
GREEN = (0, 255, 51)
BLUE = (0, 0, 255)
ORANGE = (255, 123, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
LIGHT_GREEN = (200, 255, 200)
LIGHT_RED = (250, 128, 114)
BLACK = (0, 0, 0)
DARK_BLUE = (0, 0, 100)
LIGHT_BLUE = (80, 80, 255)


class Area:
    def __init__(self, x=0, y=0, width=10, height=10, color=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = color

    def fill(self):
        pygame.draw.rect(mw, self.fill_color, self.rect)

    def outline(self, frame_color, thickness):
        pygame.draw.rect(mw, frame_color, self.rect, thickness)
    def color(self, new_color):
        self.fill_color = new_color
    def collidepoint(self, x, y):
        return self.rect.collidepoint(x, y)

class Label(Area):
    def set_text(self, text, fsize=10, text_color=(0, 0, 255)):
        self.image = pygame.font.SysFont(
            'verdana', fsize
        ).render(text, True, text_color)

    def draw(self, shift_x=0, shift_y=0):
        self.fill()
        mw.blit(
            self.image,
            (self.rect.x + shift_x, self.rect.y + shift_y)
        )

time_text = Label(0,0,50,50,back)
time_text.set_text('Tiempo:',40, DARK_BLUE)
time_text.draw(20, 20)
timer = Label(60,55,50,40,back)
timer.set_text('0', 40, DARK_BLUE)
timer.draw(0,0)

point_text = Label(350, 0, 50, 50, back)
point_text.set_text('Puntos:', 40, DARK_BLUE)
point_text.draw(20, 20)
points = Label(410, 55, 50, 40, back)
points.set_text('0', 40, DARK_BLUE)
points.draw(0, 0)

pff = []
x = 70
for i in range(4):
    card = Label(x, 170, 70, 100, YELLOW)
    card.outline((0, 0, 255), 8)
    card.set_text('CLICK', 26)
    pff.append(card)
    x += 100
frame = 0
points1 = 0
start_time = time.time()
cur_time = start_time
while True:
    if frame == 0:
        frame = 15
        R = randint(1, 4)
        for i in range(4):
            pff[i].color((255, 255, 0))
            if i+1 == R:
                pff[i].draw(10, 40)
            else:
                pff[i].fill()
    else:
        frame -= 1
    '''for event in pygame.event.get():
        if event == pygame.MOUSEBUTTONDOWN and event.button == 1:
            x, y = event.pos
            for i in range(4):
                if pff[i].collidepoint(x, y):
                    if i + 1 == R:
                        pff[i].color(GREEN)
                    else:
                        pff[i].color(RED)
                pff[i].fill()'''
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            x, y = event.pos
            for i in range(4):
                if pff[i].collidepoint(x,y):
                    if i + 1 == R:# si hay una etiqueta en la tarjeta, la coloreamos verde, y sumamos un punto 
                          pff[i].color(GREEN)
                          points1 += 1
                    else: # de lo contrario la coloreamos en rojo, y restamos un punto
                        pff[i].color(RED)
                        points1 -= 1
                pff[i].fill()
                points.set_text(str(points1), 40, DARK_BLUE)
                points.draw(0, 0)
    new_time = time.time()
    if int(new_time) - int(cur_time) == 1: # comprobar si hay una diferencia de 1 segundo entre el tiempo anterior y el nuevo
        timer.set_text(str(int(new_time - start_time)),40, DARK_BLUE)
        timer.draw(0,0)
        cur_time = new_time
    if new_time - start_time  >= 11:
       win = Label(0, 0, 500, 500, LIGHT_RED)
       win.set_text("Se terminó el tiempo!!!", 45, DARK_BLUE)
       win.draw(100, 160)
       break
    if points1 >= 5:
       win = Label(0, 0, 500, 500, LIGHT_GREEN)
       win.set_text("Ganaste!!!", 60, DARK_BLUE)
       win.draw(160, 140)
       resul_time = Label(80, 200, 250, 250, LIGHT_GREEN)
       resul_time.set_text("Tiempo para completar: " + str (int(new_time - start_time)) + " seg", 40, DARK_BLUE)
       resul_time.draw(-20, 20)
       break

    pygame.display.update()
    clock.tick(30)
pygame.display.update()