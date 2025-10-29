import pygame
import random

# Inicialización de Pygame
pygame.init()

# Definición de colores
negro = (0, 0, 0)
blanco = (255, 255, 255)
rojo = (213, 50, 80)
verde = (0, 255, 0)
azul = (50, 153, 213)

# Dimensiones de la pantalla
ancho_pantalla = 800
alto_pantalla = 600
pantalla = pygame.display.set_mode((ancho_pantalla, alto_pantalla))
pygame.display.set_caption('Juego de la Culebrita')

# Reloj para controlar la velocidad del juego
reloj = pygame.time.Clock()

# Tamaño y velocidad de la serpiente
tamano_bloque_serpiente = 20
velocidad_serpiente = 15

# Fuentes para el texto
fuente_estilo = pygame.font.SysFont("bahnschrift", 25)
fuente_puntuacion = pygame.font.SysFont("comicsansms", 35)


def tu_puntuacion(puntuacion):
    """Muestra la puntuación actual en la pantalla."""
    valor = fuente_puntuacion.render("Tu Puntuación: " + str(puntuacion), True, azul)
    pantalla.blit(valor, [0, 0])


def nuestra_serpiente(tamano_bloque, lista_serpiente):
    """Dibuja la serpiente en la pantalla."""
    for x in lista_serpiente:
        pygame.draw.rect(pantalla, verde, [x[0], x[1], tamano_bloque, tamano_bloque])


def mensaje(msg, color):
    """Muestra un mensaje en la pantalla."""
    mesg = fuente_estilo.render(msg, True, color)
    pantalla.blit(mesg, [ancho_pantalla / 6, alto_pantalla / 3])


def ciclo_de_juego():
    """Función principal que contiene la lógica del juego."""
    juego_terminado = False
    juego_cerrado = False

    # Posición inicial de la serpiente
    x1 = ancho_pantalla / 2
    y1 = alto_pantalla / 2

    # Cambio en la posición
    x1_cambio = 0
    y1_cambio = 0

    # Lista que almacena los bloques del cuerpo de la serpiente
    lista_serpiente = []
    longitud_serpiente = 1

    # Posición aleatoria de la comida
    comida_x = round(random.randrange(0, ancho_pantalla - tamano_bloque_serpiente) / 20.0) * 20.0
    comida_y = round(random.randrange(0, alto_pantalla - tamano_bloque_serpiente) / 20.0) * 20.0

    while not juego_terminado:

        while juego_cerrado == True:
            pantalla.fill(blanco)
            mensaje("¡Has perdido! Presiona C para jugar de nuevo o Q para salir", rojo)
            tu_puntuacion(longitud_serpiente - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        juego_terminado = True
                        juego_cerrado = False
                    if event.key == pygame.K_c:
                        ciclo_de_juego()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                juego_terminado = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_cambio = -tamano_bloque_serpiente
                    y1_cambio = 0
                elif event.key == pygame.K_RIGHT:
                    x1_cambio = tamano_bloque_serpiente
                    y1_cambio = 0
                elif event.key == pygame.K_UP:
                    y1_cambio = -tamano_bloque_serpiente
                    x1_cambio = 0
                elif event.key == pygame.K_DOWN:
                    y1_cambio = tamano_bloque_serpiente
                    x1_cambio = 0

        # Comprobar si la serpiente choca con los bordes
        if x1 >= ancho_pantalla or x1 < 0 or y1 >= alto_pantalla or y1 < 0:
            juego_cerrado = True
        
        # Actualizar la posición de la serpiente
        x1 += x1_cambio
        y1 += y1_cambio
        pantalla.fill(negro)
        
        # Dibujar la comida
        pygame.draw.rect(pantalla, blanco, [comida_x, comida_y, tamano_bloque_serpiente, tamano_bloque_serpiente])
        
        # Cabeza de la serpiente
        cabeza_serpiente = []
        cabeza_serpiente.append(x1)
        cabeza_serpiente.append(y1)
        lista_serpiente.append(cabeza_serpiente)
        
        # Mantener la longitud de la serpiente
        if len(lista_serpiente) > longitud_serpiente:
            del lista_serpiente[0]

        # Comprobar si la serpiente choca consigo misma
        for x in lista_serpiente[:-1]:
            if x == cabeza_serpiente:
                juego_cerrado = True

        # Dibujar la serpiente
        nuestra_serpiente(tamano_bloque_serpiente, lista_serpiente)
        
        # Mostrar la puntuación
        tu_puntuacion(longitud_serpiente - 1)

        # Actualizar la pantalla
        pygame.display.update()

        # Comprobar si la serpiente come la comida
        if x1 == comida_x and y1 == comida_y:
            comida_x = round(random.randrange(0, ancho_pantalla - tamano_bloque_serpiente) / 20.0) * 20.0
            comida_y = round(random.randrange(0, alto_pantalla - tamano_bloque_serpiente) / 20.0) * 20.0
            longitud_serpiente += 1

        # Controlar la velocidad del juego
        reloj.tick(velocidad_serpiente)

    pygame.quit()
    quit()


ciclo_de_juego()
