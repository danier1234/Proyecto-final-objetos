import pygame,sys
import random
pygame.init
lista=[ #primera columna
    {(170,110)},{(170,201)},{(170,292)},{(170,283)},{(170,474)},{(170,565)},
    #primera fila
    {(249,110)},{(328,110)},{(407,110)},{(486,110)},{(565,110)},
    #segunda columna
    {(565,201)},{(565,292)},{(565,383)},{(565,474)},{(565,565)},
    #segunda fila
    {(249,590)},{(328,590)},{(407,590)},{(486,590)}, ]
#definir color
black =( 0, 0, 0)
white=( 255, 255, 255)
red=(255, 0, 0)
#definir tamaño de nuestra ventana
zize = (860,905)
#creamos la ventana
#creamos reloj
#creamos un nombre
#definimos las imagenes
screen=pygame.display.set_mode(zize)
pygame.display.set_caption('juego final')
clock= pygame.time.Clock()
da=pygame.image.load("danierrr.jpeg").convert()

#definimos las frutas
#cereza
cereza= pygame.image.load("re.png")
cereza= pygame.transform.scale(cereza,(78,90))
#manzana
manzana= pygame.image.load("apple.png")
manzana= pygame.transform.scale(manzana,(78,90))
#naranja
naranja= pygame.image.load("naranja.png")
naranja= pygame.transform.scale(naranja,(78,90))
#campana
campana= pygame.image.load("campana.png")
campana= pygame.transform.scale(campana,(78,90))
#melon
melon= pygame.image.load("melon.png")
melon=pygame.transform.scale(melon,(78,90))
#sandia
sandia= pygame.image.load("sandia.png")
sandia= pygame.transform.scale(sandia,(78,90))
#estrella
estrella=pygame.image.load("estrella.png")
estrella=pygame.transform.scale(estrella,(78,90))
#77
seven=pygame.image.load("77.png")
seven=pygame.transform.scale(seven,(78,90))
#bar
bar=pygame.image.load("ba.png")
bar=pygame.transform.scale(bar,(78,90))
#bar/bar
bar2=pygame.image.load("barbar.png")
bar2=pygame.transform.scale(bar2,(78,90))

#direcciones del cuadro en las condiciones
move_down = True
move_right = False
move_up = False
move_left = False
#creamos copitos de nieve P/1
coor_lista=[]
for i in range(100):
    x = random.randint(0,900)
    y = random.randint(0,800)
    coor_lista.append([x,y])
#creamos el cuadro de la ruleta
speed = 160
cuadri_r={"color":red,
        "size": (78,90),
        "posicion":[170,110],
        "speed": 0,
        "movimiento": False}

#Animamos el cuadro
coord_x=170
coord_y=110
# velocidas a la que se movera
speed_x=3
speed_y=3

while True:
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            sys.exit()
    # Mover el cuadro rojo hacia abajo
    if move_down and coord_y < 565:
        coord_y += speed
        if coord_y >= 565 or speed <= 0:
            coord_y = 565
            move_down = False
            move_right = True
    # Mover el cuadro rojo a la derecha
    elif move_right and coord_x < 565:
        coord_x += speed
        if coord_x >= 565 or speed <= 0:
            coord_x = 565
            move_right = False
            move_up = True
    # Mover el cuadro rojo hacia arriba
    elif move_up and coord_y > 110:
        coord_y -= speed
        if coord_y <= 110 or speed <= 0:
            coord_y = 110
            move_up = False
            move_left = True
    # Mover el cuadro rojo a la izquierda
    elif move_left and coord_x > 170:
        coord_x -= speed
        if coord_x <= 170 or speed <= 0:
            coord_x = 170
            move_left = False
            move_down = True
            
    #color de fondo
    screen.blit(da,[0,0])
    
    for coordenadas in coor_lista:
        x = coordenadas[0]
        y = coordenadas[1]
        pygame.draw.circle(screen, white, (x,y),4)
        coordenadas[1] +=1
    clock.tick(30)
    
    #zona para dibujar
    for q in range(100,700,100):
        #primera columna
        pygame.draw.rect(screen,white, (170, 110, 78,90))
        pygame.draw.rect(screen,white, (170, 201, 78,90))
        pygame.draw.rect(screen,white, (170, 292, 78,90))
        pygame.draw.rect(screen,white, (170, 383, 78,90))
        pygame.draw.rect(screen,white, (170, 474, 78,90))
        pygame.draw.rect(screen,white, (170, 565, 78,90))
        #primera fila
        pygame.draw.rect(screen,white, (249, 110, 78,90))
        pygame.draw.rect(screen,white, (328, 110, 78,90))
        pygame.draw.rect(screen,white, (407, 110, 78,90))
        pygame.draw.rect(screen,white, (486, 110, 78,90))
        pygame.draw.rect(screen,white, (565, 110, 78,90))
        #segunda columna
        pygame.draw.rect(screen,white, (565, 201, 78,90))
        pygame.draw.rect(screen,white, (565, 292, 78,90))
        pygame.draw.rect(screen,white, (565, 383, 78,90))
        pygame.draw.rect(screen,white, (565, 474, 78,90))
        pygame.draw.rect(screen,white, (565, 565, 78,90))
        #segunda fila
        pygame.draw.rect(screen,white, (249, 565, 78,90))
        pygame.draw.rect(screen,white, (328, 565, 78,90))
        pygame.draw.rect(screen,white, (407, 565, 78,90))
        pygame.draw.rect(screen,white, (486, 565, 78,90))
    
    pygame.draw.rect(screen,red, (coord_x, coord_y, 78,90))  # Aquí está la corrección
    
    #cerezas
    screen.blit(cereza,(170,201))
    
    #naranjas
    screen.blit(naranja,(170,110))
    screen.blit(naranja,(565,565))
    #manzanas
    screen.blit(manzana,(407, 110))
    
    pygame.display.flip()
    
    