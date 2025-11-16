import pygame, sys, os
import random
# Importación de la librería que proporciona el acceso a las funciones y clases para el desarrollo de juegos.
pygame.init()
pygame.mixer.init()

# Archivo para almacenar el puntaje máximo y el nombre del usuario
ARCHIVO_PUNTAJE = "puntaje.txt"

# Configuración de la pantalla
reversa = False
ancho = 650
altura= 650
screen = pygame.display.set_mode((ancho, altura))
            
# Configuración del reloj
clock = pygame.time.Clock()


# Cuadrado 1
pos = [20, 20]  
vel = [350, 350]
rect_x = 20
rect_y = 20

# Cuadrado 2
pos_2 = [0, 325]  
vel_2 = [300, 300]
rect_x2 = 20
rect_y2 = 20

# Cyadrado 3
pos_3 = [630, 0]  
vel_3 = [-350, 350]
rect_x3 = 20
rect_y3 = 20

# Cuadrado 4
pos_4 = [335, 335]  
vel_4 = [250, 250]
rect_x4 = 20
rect_y4 = 20

# Cuadrado 5
pos_5 = [335, 100]  
vel_5 = [0, 0]
rect_x5 = 20
rect_y5 = 20

# Cuadrado 6
pos_6 = [335, 630]  
vel_6 = [0, 0]
rect_x6 = 20
rect_y6 = 20


# Variable de bucle principal
running = True

# Temporizador para cambiar la dirección cada 5 segundos
segundos = pygame.time.get_ticks() + 5000  

# Imganes de fondo 
fondo = pygame.image.load("img/espacio.jpg").convert()
inicio = pygame.image.load("img/inicio.jpeg").convert()
nom = pygame.image.load("img/1.jpeg").convert()
game = pygame.image.load("img/game.jpeg").convert()

# Efectos de sonido 
puntaje_music = pygame.mixer.Sound("audio/puntos.wav")
explosion = pygame.mixer.Sound("audio/explosion.wav")
comida = pygame.mixer.Sound("audio/comida.wav")
clik = pygame.mixer.Sound("audio/clik.wav")
music_1 = pygame.mixer.Sound("audio/music_1.wav")




# Funciones para cuando se ha perdido 
def continuar_jugando():
    global puntuacion
    puntuacion = 0
    
    # Volver a acomodar los cuadrados
    pos[0], pos[1] = 20, 20
    pos_2[0], pos_2[1] = 0, 325
    pos_3[0], pos_3[1] = 630, 20
    pos_4[0], pos_4[1] = 335, 335
    pos_5[0], pos_5[1] = 335, 100
    pos_6[0], pos_6[1] = 335, 630

    # Reiniciar las velocidad a cero del cuadrado del usuario
    vel_5[0], vel_5[1] = 0, 0
    

# Funcion para volver al menu 
def volver_al_menu():
    global  jugando, en_menu, ingresar_nombre
    jugando = True
    en_menu = True
    ingresar_nombre = False
    
    pos[0], pos[1] = 20, 20
    pos_2[0], pos_2[1] = 0, 325
    pos_3[0], pos_3[1] = 630, 0
    pos_4[0], pos_4[1] = 335, 335
    pos_5[0], pos_5[1] = 335, 100
    pos_6[0], pos_6[1] = 335, 630
    
    vel_5[0], vel_5[1] = 0, 0
    
    
# Funcion para la declaracion de las teclas 
def game_over():
    screen.blit(game, [0, 0])
    tamaño = pygame.font.Font(None, 80)
    tamaño_2 = pygame.font.Font(None, 40)
    texto = tamaño.render("¡PERDISTE!", True, "red")
    screen.blit(texto, (ancho // 2 - 120, altura // 26 + 40 ))

    continuar_texto = tamaño_2.render("1. Continuar Jugando", True, "white")
    volver_menu_texto = tamaño_2.render("2. Volver al Menú Principal", True, "white")

    screen.blit(continuar_texto, (ancho // 2 - 120, altura // 2 + 40))
    screen.blit(volver_menu_texto, (ancho // 2 - 180, altura // 2 + 80))

    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    clik.play()
                    music_1.play()
                    continuar_jugando()
                    return
                elif event.key == pygame.K_2:
                    clik.play()
                    volver_al_menu()
                    return

# Cargar el puntaje máximo y el nombre del usuario desde el archivo
nombre_usuario = ""
puntaje_maximo = 0
if os.path.exists(ARCHIVO_PUNTAJE):
    with open(ARCHIVO_PUNTAJE, "r") as archivo:
        contenido = archivo.readline().split()
        if len(contenido) == 2:
            nombre_usuario, puntaje_maximo = contenido

# Puntuación
puntuacion = 0

# Función para mostrar el menú
def mostrar_menu():
    screen.blit(inicio, [0, 0])
    fuente_pequeña = pygame.font.Font(None, 45)
    fuente = pygame.font.Font(None, 35)
    
    indicacion = fuente.render("Presiona la tecla del número", True, "white")
    jugar_texto = fuente_pequeña.render("1. Jugar", True, "white")
    nueva_partida_texto = fuente_pequeña.render("2. Nueva Partida", True, "white")
    salir_texto = fuente_pequeña.render("3. Salir", True, "white")
    
    screen.blit(indicacion, (ancho // 4, altura // 3))
    screen.blit(jugar_texto, (ancho // 3, altura // 2))
    screen.blit(nueva_partida_texto, (ancho // 3, altura // 2 + 40))
    screen.blit(salir_texto, (ancho // 3, altura // 2 + 80))
    
    
    
    pygame.display.flip()
    
    
jugando = True
en_menu = True
ingresar_nombre = False
nombre_ingresado = ""


# Inicia el bucle principal
while running:
    dt = clock.tick(30) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                vel_5[1] += (-300)
            elif event.key == pygame.K_s:
                vel_5[1] += (300)
            elif event.key == pygame.K_LEFT:
                vel_5[0] += (-300)
            elif event.key == pygame.K_RIGHT:
                vel_5[0] += (300)
                
                
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_w:
                vel_5[1] += (300)
            elif event.key == pygame.K_s:
                vel_5[1] += (-300)
            elif event.key == pygame.K_LEFT:
                vel_5[0] += (300)
            elif event.key == pygame.K_RIGHT:
                vel_5[0] += (-300)
                           
      # Identificar si se atrapo el cuadrado
    if (
        pos_5[0] < pos_6[0] + rect_x6
        and pos_5[0] + rect_x5 > pos_6[0]
        and pos_5[1] < pos_6[1] + rect_y6
        and pos_5[1] + rect_y5 > pos_6[1]
    ):
        comida.play()
        
        puntuacion += 1
        if puntuacion > int(puntaje_maximo):
            puntaje_maximo = puntuacion
            puntaje_music.play()
            
        # Si se atrapa, reubicar el cuadrado en otra posicion aleatoria
        pos_6 = [random.randint(50, ancho - rect_x6), random.randint(0, altura - rect_y6)]   
       
     # Verificar colisión con los cuadrados de enemigos
    if (
        pos_5[0] < pos[0] + rect_x
        and pos_5[0] + rect_x5 > pos[0]
        and pos_5[1] < pos[1] + rect_y
        and pos_5[1] + rect_y5 > pos[1]
    ) or (
        pos_5[0] < pos_2[0] + rect_x2
        and pos_5[0] + rect_x5 > pos_2[0]
        and pos_5[1] < pos_2[1] + rect_y2
        and pos_5[1] + rect_y5 > pos_2[1]
    ) or (
        pos_5[0] < pos_3[0] + rect_x3
        and pos_5[0] + rect_x5 > pos_3[0]
        and pos_5[1] < pos_3[1] + rect_y3
        and pos_5[1] + rect_y5 > pos_3[1]
    ) or (
        pos_5[0] < pos_4[0] + rect_x4
        and pos_5[0] + rect_x5 > pos_4[0]
        and pos_5[1] < pos_4[1] + rect_y4
        and pos_5[1] + rect_y5 > pos_4[1]
        
    ):  
        music_1.stop()
        explosion.play()
        
        
        
        game_over()
          
                   
    pos_5[0] = max(0, min(pos_5[0], ancho - rect_x5))
    pos_5[1] = max(0, min(pos_5[1], altura - rect_y5))
    
    # Bucle para poder utilizar el menu 
    while en_menu:
        mostrar_menu()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                jugando = False
                en_menu = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_1:
                    clik.play()
                    music_1.play()
                    en_menu = False
                elif evento.key == pygame.K_2:
                    clik.play()
                    puntuacion = 0
                    puntaje_maximo = 0
                    en_menu = False
                    ingresar_nombre = True
                elif evento.key == pygame.K_3:
                        clik.play()
                        pygame.quit()
                        sys.exit()
                        
    # Funcion para poder ingresar el nombre del nuvo usuario               
    while ingresar_nombre:
        screen.blit(nom, [0, 0])
        fuente = pygame.font.Font(None, 40)
        mensaje = fuente.render("Ingresa tu nombre y presiona Enter:", True, "white")
        screen.blit(mensaje, (ancho // 4, altura // 3))
        entrada_nombre = fuente.render(nombre_ingresado, True, "white")
        screen.blit(entrada_nombre, (ancho // 3, altura // 2))
        pygame.display.flip()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                jugando = False
                ingresar_nombre = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    clik.play()
                    music_1.play()
                    nombre_usuario = nombre_ingresado.strip()
                    ingresar_nombre = False
                elif evento.key == pygame.K_BACKSPACE:
                    nombre_ingresado = nombre_ingresado[:-1]
                else:
                    nombre_ingresado += evento.unicode
                    
                    

    # Llenar la pantalla con color rojo para borrar cualquier cosa del último fotograma.
    screen.blit(fondo, [0,0])
    

    # Función para poder crear el cuadrado con sus parámetros de la importación de la librería
    
    pygame.draw.line(screen, "blue", [0,0], [0,650],3)
    pygame.draw.line(screen, "blue", [0,0], [650,0],3)
    pygame.draw.line(screen, "blue", [650,0], [650,650],3)
    pygame.draw.line(screen, "blue", [650,650], [0,650],3)
    
    # pygame.draw.polygon(screen, (28, 0, 0), [[250,0], [0,250],[250,500], [500,250]])
    
    pygame.draw.rect(screen, "green", (pos[0], pos[1], rect_x, rect_y))
    
    pygame.draw.rect(screen, "yellow", (pos_2[0], pos_2[1], rect_x2, rect_y2))
    
    pygame.draw.rect(screen, "green", (pos_3[0], pos_3[1], rect_x3, rect_y3))
    
    pygame.draw.rect(screen, "blue", (pos_4[0], pos_4[1], rect_x4, rect_y4))
    
    pygame.draw.rect(screen, "red", (pos_5[0], pos_5[1], rect_x5, rect_y5))
    
    pygame.draw.rect(screen, "white", (pos_6[0], pos_6[1], rect_x6, rect_y6))
    
    # Mostrar puntuación
    fuente = pygame.font.Font(None, 36)
    texto_puntuacion = fuente.render(f"Puntuación: {puntuacion} - Máximo: {puntaje_maximo}", True, "white")
    screen.blit(texto_puntuacion, (10, 10))
    
    # Mostrar nombre del jugador
    texto_nombre = fuente.render(f"Jugador: {nombre_usuario}", True, "white")
    screen.blit(texto_nombre, (10, altura - 40))
    
    # Guardar el puntaje máximo y el nombre del usuario en el archivo
    if nombre_usuario:
        with open(ARCHIVO_PUNTAJE, "w") as archivo:
            archivo.write(f"{nombre_usuario} {puntaje_maximo}")
    
    # Esta función actualiza la pantalla con los cambios realizados
    pygame.display.flip()

    # Actualizar la posición basada en la velocidad y el tiempo transcurrido
    # 1
    pos[0] += vel[0] * dt 
    pos[1] += vel[1] * dt  
    
    # 2
    pos_2[0] += vel_2[0] * dt 
    pos_2[1] += vel_2[1] * dt  
    
    # 3
    pos_3[0] += vel_3[0] * dt 
    pos_3[1] += vel_3[1] * dt 
    
    # 4
    pos_4[0] += vel_4[0] * dt 
    pos_4[1] += vel_4[1] * dt 
    
    # 5
    pos_5[0] += vel_5[0] * dt 
    pos_5[1] += vel_5[1] * dt 
    
    # 6
    pos_6[0] += vel_6[0] * dt 
    pos_6[1] += vel_6[1] * dt
    
    
    
    # Cambiar dirección si alcanza los límites
    if pos[0] < 0 or pos[0] >= ancho - rect_x:
        vel[0] =- vel[0]
    if pos[1] < 0 or pos[1] >= altura - rect_y:
        vel[1] =- vel[1]
        
    # 2
    if pos_2[0] < 0 or pos_2[0] >= ancho - rect_x2:
        vel_2[0] =- vel_2[0]
    if pos_2[1] < 0 or pos_2[1] >= altura - rect_y2:
        vel_2[1] =- vel_2[1]
        
    # 3
    if pos_3[0] < 0 or pos_3[0] >= ancho - rect_x3:
        vel_3[0] =- vel_3[0]
    if pos_3[1] < 0 or pos_3[1] >= altura - rect_y3:
        vel_3[1] =- vel_3[1]
        
    # 4
    if pos_4[0] < 0 or pos_4[0] >= ancho - rect_x4:
        vel_4[0] =- vel_4[0]
    if pos_4[1] < 0 or pos_4[1] >= altura - rect_y4:
        vel_4[1] =- vel_4[1]
     
    
    # Verificar el temporizador y cambiar la dirección aleatoriamente cada 5 segundos
    
    tiempo = pygame.time.get_ticks() # sirve para medir el tiempo trascurrido 
    if tiempo >= segundos:
        vel_4 = [random.uniform(-500, 300), random.uniform(-300, 300)] # Se ustiliza para gregar una velocidad aleatorio
        segundos = tiempo + 5000 # Volver a cargar los segundos
        # La función uniform se utiliza para generar números de punto flotante aleatorios 
    
    # En esta función se limita la velocidad de los fotogramas a 60 por segundo, lo que ayuda a controlar la velocidad del juego.
    clock.tick(60)


# Es el cierre de pygame al salir del bucle.
pygame.quit()
sys.exit()
