
import pygame                                                                                                                                                                                                                                                                                                                                                                                                            #creado por danier mosquera
import sys                                                                                                                                                                                                                                                                                                                                                                                                                #creado por danier mosquera
import random                                                                                                                                                                                                                                                                                                                                                                                                              #creado por danier mosquera
coins = 0
bonus = 0
class RectanguloPersonalizado:
    def __init__(self, rect_id, x, y, width, height):
        self.id = rect_id
        self.rect = pygame.Rect(x, y, width, height)
        self.color = (255,0,0)
        self.color_original = (255,255,255)

# Inicializar Pygame
pygame.init()
white=( 255, 255, 255)
#cereza
cereza= pygame.image.load("re.png")
cereza= pygame.transform.scale(cereza,(78,90))
#manzana
manzana= pygame.image.load("apple.png")
manzana= pygame.transform.scale(manzana,(70,77))
#naranja
naranja= pygame.image.load("naranja.png")
naranja= pygame.transform.scale(naranja,(70,77))
#campana
campana= pygame.image.load("campana.png")
campana= pygame.transform.scale(campana,(78,90))
#melon
melon= pygame.image.load("melon.png")
melon=pygame.transform.scale(melon,(70,77))
#sandia
sandia= pygame.image.load("sandia.png")
sandia= pygame.transform.scale(sandia,(70,77))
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
# Configurar la pantalla
width, height = 900,906
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Rectángulos Personalizados')
clock= pygame.time.Clock()
da=pygame.image.load("danierrr.jpeg").convert()
# Crear algunos rectángulos personalizados
rect1 = RectanguloPersonalizado(0, 170, 110, 78,90)
rect2 = RectanguloPersonalizado(1, 170, 201, 78,90)
rect3 = RectanguloPersonalizado(2, 170, 292, 78,90)
rect4 = RectanguloPersonalizado(3, 170, 383, 78,90)
rect5 = RectanguloPersonalizado(4, 170, 474, 78,90)
rect6 = RectanguloPersonalizado(5, 170, 565, 78,90)
rect7 = RectanguloPersonalizado(6, 249, 565, 78,90)
rect8 = RectanguloPersonalizado(7, 328, 565, 78,90)
rect9 = RectanguloPersonalizado(8, 407, 565, 78,90)
rect10 = RectanguloPersonalizado(9, 486, 565, 78,90)
rect11 = RectanguloPersonalizado(10, 565, 565, 78,90)
rect12 = RectanguloPersonalizado(11, 565, 474, 78,90) 
rect13 = RectanguloPersonalizado(12, 565, 383, 78,90)
rect14 = RectanguloPersonalizado(13, 565, 292, 78,90)
rect15 = RectanguloPersonalizado(14, 565, 201, 78,90)
rect16 = RectanguloPersonalizado(15, 565, 110, 78,90)
rect17 = RectanguloPersonalizado(16, 486, 110, 78,90)
rect18 = RectanguloPersonalizado(17, 407, 110, 78,90)
rect19 = RectanguloPersonalizado(18, 328, 110, 78,90)
rect20 = RectanguloPersonalizado(19, 249, 110, 78,90)

# Lista de rectángulos
rectangulos = [rect1, rect2, rect3, rect4, rect5, rect6, rect7, rect8, rect9, rect10, rect11, rect12, rect13, rect14,
               rect15, rect16, rect17, rect18, rect19, rect20]

contador = 0
#tomarlo como indice de la lista de rectangulos
azar=False
 
coins = 0
def mostrar(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion) #para mostrar pantalla

dar="Creditos:"
def creditos(texto,posicion,color):    
    myfon=pygame.font.SysFont("Arial Black", 25)
    tex=myfon.render(texto, True,color)
    screen.blit(tex, posicion)

cherry = 0
def mostrar_cherry(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)

apple = 0
def mostrar_apple(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)
    
orange = 0
def mostrar_orange(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)

campaign = 0
def mostrar_Campaign(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)
    
melo = 0
def mostrar_melon(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)
    
watermelon = 0
def mostrar_watermelon(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)
    
star = 0
def mostrar_star(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)
    
siete = 0
def mostrar_siete(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)

barr = 0
def mostrar_barr(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)

barrbar = 0
def mostrar_barrbar(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)
    
bonus = 0
def mostrar_bonus(texto, posicion, color, tamano = 60):
    fuente = pygame.font.Font(None, tamano)
    texto_render = fuente.render(texto, True, color) #render es para mostrar y el true es para la posicion
    screen.blit(texto_render, posicion)

yuli="Bonus:"
def mostrar_bons(texto,posicion,color):    
    myfon=pygame.font.SysFont("Arial Black", 25)
    tex=myfon.render(texto, True,color)
    screen.blit(tex, posicion)
bonu=0
#creamos copitos de nieve P/1
coor_lista=[]
for i in range(200):
    x = random.randint(0,900)
    y = random.randint(0,800)
    coor_lista.append([x,y])
# Bucle principal
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.KEYDOWN:  #para sumar creditos "c"
            if event.key == pygame.K_c:
                coins += 1
                if coins>=1000:
                    coins=999
        
        if event.type == pygame.KEYDOWN:  #para jugar "p"
            if event.key == pygame.K_p:
                    azar=True               
                    if (cherry or apple or orange or campaign or melo or watermelon or star or siete or barr or barrbar)>0:
                        azar = random.randint(0,19)
                        lo=azar
                        print(lo)
                        if (lo) in [1, 8 , 11 , 13 , 16]:
                            bonu=cherry
                            bonu*=2
                            cherry=0
                            apple=0
                            orange=0
                            campaign=0
                            melo=0
                            watermelon=0
                            star=0
                            siete=0
                            barr=0
                            barrbar=0
                            contador=0
                            bonus+=bonu
                            bonu=0
                            
                        if (lo) in [3 , 6 , 12 , 17]:
                            bonu=apple
                            bonu*=5
                            cherry=0
                            apple=0
                            orange=0
                            campaign=0
                            melo=0
                            watermelon=0
                            star=0
                            siete=0
                            barr=0
                            barrbar=0
                            contador=0
                            bonus+=bonu
                            bonu=0 
                            
                        if (lo) in [0 , 10]:
                            bonu=orange
                            bonu*=10
                            cherry=0
                            apple=0
                            orange=0
                            campaign=0
                            melo=0
                            watermelon=0
                            star=0
                            siete=0
                            barr=0
                            barrbar=0
                            contador=0
                            bonus+=bonu
                            bonu=0
                            
                        if (lo) in [2 , 9]:
                            bonu=campaign
                            bonu*=15
                            cherry=0
                            apple=0
                            orange=0
                            campaign=0
                            melo=0
                            watermelon=0
                            star=0
                            siete=0
                            barr=0
                            barrbar=0
                            contador=0
                            bonus+=bonu
                            bonu=0
           
                        if (lo) in [5 , 15]:
                            bonu=melo
                            bonu*=20
                            cherry=0
                            apple=0
                            orange=0
                            campaign=0
                            melo=0
                            watermelon=0
                            star=0
                            siete=0
                            barr=0
                            barrbar=0
                            contador=0
                            bonus+=bonu
                            bonu=0
  
                        if (lo) in [14]:
                            bonu=watermelon
                            bonu*=25
                            cherry=0
                            apple=0
                            orange=0
                            campaign=0
                            melo=0
                            watermelon=0
                            star=0
                            siete=0
                            barr=0
                            barrbar=0
                            contador=0
                            bonus+=bonu
                            bonu=0
                            
                        if (lo) in [4]:
                            bonu=star
                            bonu*=30
                            cherry=0
                            apple=0
                            orange=0
                            campaign=0
                            melo=0
                            watermelon=0
                            star=0
                            siete=0
                            barr=0
                            barrbar=0
                            contador=0
                            bonus+=bonu
                            bonu=0
                           
                        if (lo) in [7]:
                            bonu=siete
                            bonu*=40
                            cherry=0
                            apple=0
                            orange=0
                            campaign=0
                            melo=0
                            watermelon=0
                            star=0
                            siete=0
                            barr=0
                            barrbar=0
                            contador=0
                            bonus+=bonu
                            bonu=0
             
                        if (lo) in [18]:
                            bonu=barr
                            bonu*=50
                            cherry=0
                            apple=0
                            orange=0
                            campaign=0
                            melo=0
                            watermelon=0
                            star=0
                            siete=0
                            barr=0
                            barrbar=0
                            contador=0
                            bonus+=bonu
                            bonu=0
                            
                        if (lo) in [19]:
                            bonu=barrbar
                            bonu*=100
                            cherry=0
                            apple=0
                            orange=0
                            campaign=0
                            melo=0
                            watermelon=0
                            star=0
                            siete=0
                            barr=0
                            barrbar=0
                            contador=0
                            bonus+=bonu
                            bonu=0
                    
        if event.type == pygame.KEYDOWN:  #para sumar a cherry "a"
            if event.key == pygame.K_a:
                if coins>0:
                    coins-=1
                    cherry += 1
                    if (coins<0 or cherry>=10):
                        cherry=9
                        coins +=1
                        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:  #para sumar apple "s"
                if coins>0:
                    coins-=1
                    apple += 1
                    if (coins<0 or apple>=10):
                        apple=9
                        coins +=1
                
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:   #para sumar orange "d"
                if coins>0:
                    coins-=1
                    orange += 1
                    if (coins<0 or orange>=10):
                        orange=9
                        coins +=1
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_f:  #para sumar campaign "f"
                if coins>0:
                    coins-=1
                    campaign += 1
                    if (coins<0 or campaign>=10):
                        campaign=9
                        coins +=1    
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_g:  #para sumar melo "g"
                if coins>0:
                    coins-=1
                    melo += 1
                    if (coins<0 or melo>=10):
                        melo=9
                        coins +=1      
                        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_h:  #para sumar watermelon "h"
                if coins>0:
                    coins-=1
                    watermelon += 1
                    if (coins<0 or watermelon>=10):
                        watermelon=9
                        coins +=1      
                        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_j:  #para sumar watermelon "j"
                if coins>0:
                    coins-=1
                    star += 1
                    if (coins<0 or star>=10):
                        star=9
                        coins +=1     
                        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_k:  #para sumar watermelon "k"
                if coins>0:
                    coins-=1
                    siete += 1
                    if (coins<0 or siete>=10):
                        siete=9
                        coins +=1    

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_l:  #para sumar watermelon "l"
                if coins>0:
                    coins-=1
                    barr += 1
                    if (coins<0 or barr>=10):
                        barr=9
                        coins +=1  
                        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:  #para sumar watermelon "z"
                if coins>0:
                    coins-=1
                    barrbar += 1
                    if (coins<0 or barrbar>=10):
                        barrbar=9
                        coins +=1
                        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_m:  #para sumar watermelon "z"
                if bonus>0:
                    coins+=bonus
                    bonus=0
                                           
        # Detectar clic del mouse
        if event.type == pygame.MOUSEBUTTONDOWN: #Esta línea verifica si el tipo de evento es un clic del mouse.
            mouse_pos = pygame.mouse.get_pos() #Aquí se obtiene la posición actual del ratón en la ventana del juego
            for rect_personalizado in rectangulos:#Este bucle itera a través de una lista de rectángulos personalizados
                if rect_personalizado.rect.collidepoint(mouse_pos): #Dentro del bucle, se verifica si la posición del ratón está dentro de un rectángulo específico
                    print(f"Hiciste clic en el rectángulo con ID {rect_personalizado.id}") #si se encuentra el retangulo se imprimira esto

    # Dibujar los rectángulos en la pantalla
    screen.blit(da,[0,0])  # Llenar la pantalla con blanco
    
    for coordenadas in coor_lista:
        x = coordenadas[0]
        y = coordenadas[1]
        pygame.draw.circle(screen, white, (x,y),4)
        coordenadas[1] +=1
    clock.tick(15)

    #Pintar rectangulos en blanco
    for rect_personalizado in rectangulos:
        pygame.draw.rect(screen, rect_personalizado.color_original, rect_personalizado.rect)

    #aqui mostramos todo lo de la apuesta
    
    creditos(f"{dar}",(555, 40), (0, 0, 0) )
    
    if coins>=0:
        mostrar(f"{coins}", (680, 40), (255, 0, 0))
    elif coins<0:
        mostrar(f"0", (680, 40), (255, 0, 0))
    
    #cherry
    pygame.draw.rect(screen,white, (60, 700, 80,110))
    mostrar_cherry(f"{cherry}",(90, 700),(255, 0, 0))
    screen.blit(cereza,(60,726))
    #apple
    pygame.draw.rect(screen,white, (143, 700, 80,110))
    mostrar_apple(f"{apple}",(163,700),(255, 0, 0))
    screen.blit(manzana,(143, 732))
    #orange
    pygame.draw.rect(screen,white, (226, 700, 80,110))
    mostrar_orange(f"{orange}",(246,700),(255, 0, 0))
    screen.blit(naranja,(225,732))
    #campaign
    pygame.draw.rect(screen,white, (309, 700, 80,110))
    mostrar_Campaign(f"{campaign}",(335,700),(255,0,0))
    screen.blit(campana,(309,732))
    #melo
    pygame.draw.rect(screen,white, (392, 700, 80,110))
    mostrar_melon(f"{melo}",(412,700),(255,0,0))
    screen.blit(melon,(399,733))
    #watermelon
    pygame.draw.rect(screen,white, (475, 700, 80,110))
    mostrar_watermelon(f"{watermelon}",(495,700),(255,0,0))
    screen.blit(sandia,(479,730))
    #star
    pygame.draw.rect(screen,white, (558, 700, 80,110))
    mostrar_star(f"{star}",(583,700),(255,0,0))
    screen.blit(estrella,(558,727))
    #siete
    pygame.draw.rect(screen,white, (641, 700, 80,110))
    mostrar_siete(f"{siete}",(668,700),(255,0,0))
    screen.blit(seven,(641,720))
    #barr
    pygame.draw.rect(screen,white, (724, 700, 80,110))
    mostrar_barr(f"{barr}",(750,700),(255,0,0))
    screen.blit(bar,(725,730))
    #barrbar
    pygame.draw.rect(screen,white, (807, 700, 80,110))
    mostrar_barrbar(f"{barrbar}",(830,700),(255,0,0))
    screen.blit(bar2,(807,730))
    #bonus
    mostrar_bons(f"{yuli}",(90, 40), (0, 0, 0) ) 
    
    if bonus<=999:
        mostrar_bonus(f"{bonus}",(185,40),(255,0,0))
    elif bonus>=1000:
        mostrar_bonus(f"999",(185,40),(255,0,0))
        
    #visualizar movimiento  83
    while contador < azar:
        #coordenadas de las cerrezas
        screen.blit(cereza,(170,201))
        screen.blit(cereza,(486,110))
        screen.blit(cereza,(565,292))
        screen.blit(cereza,(407,565))
        screen.blit(cereza,(565, 474))
        #coordenadas de las bar50 y bar100 
        screen.blit(bar,(328,110))
        screen.blit(bar2,(249,110,))
        #coordenadas de las naranja
        screen.blit(naranja,(170,110))
        screen.blit(naranja,(565,565))
        #coordenadas de las melon
        screen.blit(melon,(565,110))
        screen.blit(melon,(170,565))
        #coordenadas de las manzana
        screen.blit(manzana,(407,110))
        screen.blit(manzana,(170,383))
        screen.blit(manzana,(249,565))
        screen.blit(manzana,(565,383))
        #coordenadas de las campana
        screen.blit(campana,(170,292))
        screen.blit(campana,(486,565))
        #coordenadas de las 77 
        screen.blit(seven,(328,565))
        #coordenadas de las estrella
        screen.blit(estrella,(170,474))
        #coordenadas de las sandia
        screen.blit(sandia,(565, 201))
            
        rect_personalizado = rectangulos[contador] #Se selecciona un rectángulo específico de la lista rectangulos utilizando un índice determinado por la variable contador.
        pygame.draw.rect(screen, rect_personalizado.color, rect_personalizado.rect) #Se dibuja un rectángulo en la pantalla con el color y las dimensiones específicas del rectángulo seleccionado.
        pygame.display.flip() #Se actualiza la pantalla para mostrar el rectángulo recién dibujado.
        pygame.time.delay(40) # esta es la velocidad del cuadro
        pygame.draw.rect(screen, rect_personalizado.color_original, rect_personalizado.rect) #Se vuelve a dibujar el rectángulo utilizando el color original del rectángulo.
        pygame.display.flip() #Se actualiza nuevamente la pantalla para mostrar el rectángulo con su color original.
        contador += 1 #Se incrementa el contador para avanzar al siguiente rectángulo en la lista en la siguiente iteración. pero tenia un error asi que arriba lo cadabes que jiraba contador lo igualabamos a 0
        
    #rectangulo final
    pygame.draw.rect(screen, rectangulos[azar].color, rectangulos[azar].rect) #esta parte del codigo se encarga se encarga de dibujar el rectangulo escaojido por el ramdon 
    
    #coordenadas de cerezas
    screen.blit(cereza,(170,201))
    screen.blit(cereza,(486,110))
    screen.blit(cereza,(565,292))
    screen.blit(cereza,(407,565))
    screen.blit(cereza,(565,474))
    #bar50 y bar100 
    screen.blit(bar,(328,110))
    screen.blit(bar2,(249,110,))
    #naranja
    screen.blit(naranja,(170,110))
    screen.blit(naranja,(565,565))
    #melon
    screen.blit(melon,(565, 110))
    screen.blit(melon,(170, 565))
    #manzana
    screen.blit(manzana,(407,110))
    screen.blit(manzana,(170,383))
    screen.blit(manzana,(249,565))
    screen.blit(manzana,(565,383))
    #campana
    screen.blit(campana,(170, 292))
    screen.blit(campana,(486, 565))
    #77   
    screen.blit(seven,(328, 565))
    #estrella
    screen.blit(estrella,(170, 474))
    #sandia
    screen.blit(sandia,(565, 201))

    # Actualizar la pantalla
    pygame.display.flip()
    
    
