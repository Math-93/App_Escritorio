'''from pygame import *

class GameSprite(sprite.Sprite):
   #constructor de clase
   def __init__(self, player_image, player_x, player_y, size_x, size_y):
       # Llamada al constructor de la clase (Sprite):
       sprite.Sprite.__init__(self)
       # cada sprite debe almacenar una propiedad de imagen
       self.image = transform.scale(image.load(player_image), (size_x, size_y))
  
       # cada sprite debe almacenar la propiedad rect - el rectángulo en donde está dibujado
       self.rect = self.image.get_rect()
       self.rect.x = player_x
       self.rect.y = player_y
   # el método que dibuja al personaje en la ventana
   def reset(self):
       window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
   # el método en donde el sprite es controlado por las teclas de flechas del teclado
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_x_speed,player_y_speed):
       # Llamada al constructor de la clase (Sprite):
        GameSprite.__init__(self, player_image, player_x, player_y,size_x, size_y)
  
        self.x_speed = player_x_speed
        self.y_speed = player_y_speed
    def update(self):
      mueve al personaje aplicando la velocidad actual en las direcciones horizontal y vertical
      #primero el movimiento horizontal
      if sonic.rect.x <= win_width-80 and sonic.x_speed > 0 or sonic.rect.x >= 0 and sonic.x_speed < 0:
            self.rect.x += self.x_speed
      # si vamos detrás de una pared, nos pararemos frente a él
            platforms_touched = sprite.spritecollide(self, walls, False)
            if self.x_speed > 0: #vamos a la derecha, el borde derecho del personaje aparece frente al borde izquierdo de la pared
                for p in platforms_touched:
                    self.rect.right = min(self.rect.right, p.rect.left) #si se tocaron varias paredes al mismo tiempo, entonces el borde derecho es el mínimo posible
            elif self.x_speed < 0: #vamos
                for p in platforms_touched:
                    self.rect.left = max(self.rect.left, p.rect.right) #si se tocaron varias paredes, entonces el borde izquierdo es el máximo
                    if sonic.rect.y <= win_height-80 and sonic.y_speed > 0 or sonic.rect.y >= 0 and sonic.y_speed < 0:
                        self.rect.y += self.y_speed
      # si vamos detrás de una pared, nos pararemos frente a él
                        platforms_touched = sprite.spritecollide(self, walls, False)
                if self.y_speed > 0: # yendo hacia abajo
                    for p in platforms_touched:
              #Estamos comprobando cuál de las plataformas es la más alta de las que están debajo, alineando con esta, y luego la tomamos somo apoyo:
                        self.rect.bottom = min(self.rect.bottom, p.rect.top)
                elif self.y_speed < 0: #yendo hacia arriba
                    for p in platforms_touched:
                        self.rect.top = max(self.rect.top, p.rect.bottom) #alineando el borde superior contra los bordes inferiores de las paredes que se tocaron

display.set_caption('Mi primer juego')
win_width = 700
win_height = 500
#window = display.set_mode((win_width, win_height))
#back = (119, 210, 223)
window = display.set_mode((900, 600))
back = (0, 255, 175)
window.fill(back)
pic = transform.scale(image.load('C:/Users/nikad/OneDrive/2B PRVC/PEChtml/Trabajos_python/Stardust_Speedway.jpe'), (900, 600))
sonic = Player('C:/Users/nikad/OneDrive/2B PRVC/PEChtml/Trabajos_python/Sonic.png', 10, 450, 230, 130, 0, 0)
sonic_m = GameSprite('C:/Users/nikad/OneDrive/2B PRVC/PEChtml/Trabajos_python/MetalSonic.png', 700, 400, 230, 130)
emeralds = GameSprite('C:/Users/nikad/OneDrive/2B PRVC/PEChtml/Trabajos_python/EmeraldsChaos.png', 700, 100, 230, 130)
wall = GameSprite('C:/Users/nikad/OneDrive/2B PRVC/PEChtml/Trabajos_python/Hierro.jpe', 370, 100, 50, 400)
wall2 = GameSprite('C:/Users/nikad/OneDrive/2B PRVC/PEChtml/Trabajos_python/Hierro.jpe', 350, 175, 300, 50)
walls = sprite.Group()
# añadiendo paredes al grupo
walls.add(wall)
walls.add(wall2)
run = True

# añadiendo paredes al grupo
walls.add(wall)
walls.add(wall2)
finish = False

while run:
    window.blit(pic, (0, 0))
    #window.fill(back)
    wall.reset()
    wall2.reset()
    sonic.reset()
    time.delay(50)
    for i in event.get():
        if i.type == QUIT:
            run = False
        elif i.type == KEYDOWN:
            if i.key == K_LEFT:
                sonic.x_speed =- 10
            elif i.key == K_RIGHT:
                sonic.x_speed = 10
            elif i.key == K_UP:
                sonic.y_speed =- 10
            elif i.key == K_DOWN:
                sonic.y_speed = 10
        elif i.type == KEYUP:
            if i.key == K_LEFT:
                sonic.x_speed = 0
            elif i.key == K_RIGHT:
                sonic.x_speed = 0
            elif i.key == K_UP:
                sonic.y_speed = 0
            elif i.key == K_DOWN:
                sonic.y_speed = 0
        if not finish:
            window.fill(back)# rellenar la ventana con color
            # dibujar objetos
            # w1.reset()
            # w2.reset()
            walls.draw(window)
        sonic_m.reset()
        emeralds.reset()
        sonic.reset()
   # activar el movimiento
        sonic.update()
   # Comprobar la colisión del personaje con el enemigo y las paredes
        if sprite.collide_rect(sonic, sonic_m):
            finish = True
       # calcular la relación de aspecto
            img = image.load('game-over_1.png')
            d = img.get_width() // img.get_height()
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (win_height * d, win_height)), (90, 0))


        if sprite.collide_rect(sonic, emeralds):
            finish = True
            img = image.load('thumb.jpg')
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (win_width, win_height)), (0, 0))


    display.update()'''
from pygame import *


class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y):
        sprite.Sprite.__init__(self)

        self.image = transform.scale(
            image.load(player_image).convert_alpha(),
            (size_x, size_y)
        )

        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, self.rect)


class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y,
                 player_x_speed, player_y_speed):
        GameSprite.__init__(
            self, player_image, player_x, player_y, size_x, size_y
        )

        self.x_speed = player_x_speed
        self.y_speed = player_y_speed

    def update(self):
        # Primero movemos al personaje horizontalmente.
        self.rect.x += self.x_speed

        # Evitamos que salga por los bordes laterales.
        self.rect.x = max(
            0, min(self.rect.x, win_width - self.rect.width)
        )

        paredes_tocadas = sprite.spritecollide(self, walls, False)

        for pared in paredes_tocadas:
            if self.x_speed > 0:
                self.rect.right = min(self.rect.right, pared.rect.left)
            elif self.x_speed < 0:
                self.rect.left = max(self.rect.left, pared.rect.right)

        # Despues movemos al personaje verticalmente.
        self.rect.y += self.y_speed

        # Evitamos que salga por los bordes superior e inferior.
        self.rect.y = max(
            0, min(self.rect.y, win_height - self.rect.height)
        )

        paredes_tocadas = sprite.spritecollide(self, walls, False)

        for pared in paredes_tocadas:
            if self.y_speed > 0:
                self.rect.bottom = min(self.rect.bottom, pared.rect.top)
            elif self.y_speed < 0:
                self.rect.top = max(self.rect.top, pared.rect.bottom)


class Enemy(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y,
                 player_speed):
        GameSprite.__init__(
            self, player_image, player_x, player_y, size_x, size_y
        )

        self.speed = player_speed
        self.side = 'left'

    def update(self):
        # El enemigo patrulla entre la pared y el borde de la ventana.
        limite_izquierdo = 420
        limite_derecho = win_width - self.rect.width

        if self.side == 'left':
            self.rect.x -= self.speed

            if self.rect.x <= limite_izquierdo:
                self.rect.x = limite_izquierdo
                self.side = 'right'

        else:
            self.rect.x += self.speed

            if self.rect.x >= limite_derecho:
                self.rect.x = limite_derecho
                self.side = 'left'


init()

win_width = 1300
win_height = 650

window = display.set_mode((win_width, win_height))
display.set_caption('Mi primer juego')

reloj = time.Clock()

# Cambia esta carpeta si las imagenes estan en otra ubicacion.
carpeta = 'C:/Users/nikad/OneDrive/2B PRVC/PEChtml/Trabajos_python/'

# Fondo.
pic = transform.scale(
    image.load(carpeta + 'Stardust_Speedway.jpe').convert(),
    (win_width, win_height)
)

# Jugador.
sonic = Player(
    carpeta + 'Sonic.png',
    10, 450, 230, 130, 0, 0
)

# Enemigo.
sonic_m = Enemy(
    carpeta + 'MetalSonic.png',
    win_width - 230, 400, 230, 130, 8
)

# Meta.
emeralds = GameSprite(
    carpeta + 'EmeraldsChaos.png',
    win_width - 230, 100, 230, 130
)

# Paredes.
wall = GameSprite(
    carpeta + 'Hierro.jpe',
    370, 100, 50, 400
)

wall2 = GameSprite(
    carpeta + 'Hierro.jpe',
    350, 175, 300, 50
)

walls = sprite.Group()
walls.add(wall, wall2)

# Cargamos las pantallas finales una sola vez.
game_over = transform.scale(
    image.load(carpeta + 'Game Over.jpg').convert(),
    (win_width, win_height)
)

you_win = transform.scale(
    image.load(carpeta + 'You Win.jpg').convert(),
    (win_width, win_height)
)

run = True
end = False
imagen_final = None

while run:
    for evento in event.get():
        if evento.type == QUIT:
            run = False

        elif evento.type == KEYDOWN and evento.key == K_ESCAPE:
            run = False

    if not run:
        break

    # Solo permitimos movimiento mientras la partida sigue activa.
    if not end:
        teclas = key.get_pressed()

        sonic.x_speed = 0
        sonic.y_speed = 0

        if teclas[K_LEFT]:
            sonic.x_speed -= 10

        if teclas[K_RIGHT]:
            sonic.x_speed += 10

        if teclas[K_UP]:
            sonic.y_speed -= 10

        if teclas[K_DOWN]:
            sonic.y_speed += 10

        # Primero movemos a los personajes.
        sonic.update()
        sonic_m.update()

        # Para comparar dos sprites usamos collide_rect.
        if sprite.collide_rect(sonic, sonic_m):
            end = True
            imagen_final = game_over

        elif sprite.collide_rect(sonic, emeralds):
            end = True
            imagen_final = you_win

    if end:
        # La pantalla final permanece visible y el movimiento se detiene.
        window.blit(imagen_final, (0, 0))

    else:
        window.blit(pic, (0, 0))
        walls.draw(window)
        sonic_m.reset()
        emeralds.reset()
        sonic.reset()
#!hola mundo  
    display.update()
    reloj.tick(20)

quit()