from collections import namedtuple
import random
TAMANNO_LETRA = 20
FPS_inicial = 3
TIEMPO_MAX = 65

ANCHO = 800
ALTO = 600
COLOR_LETRAS = (0,255,255)
COLOR_FONDO = (0,0,0)
COLOR_TEXTO = (200,200,200)
COLOR_TIEMPO_FINAL = (51,0,0)
CANTIDAD_DE_VIDAS = 5
Punto = namedtuple('Punto','x y')
creadores = ["Nahuel Leiva", "Juan Sillak"]
COLOR_RANDOM1 = (random.randint(1,255),random.randint(1,255),random.randint(1,255))
COLOR_RANDOM2 = (random.randint(1,255),random.randint(1,255),random.randint(1,255))
COLOR_RANDOM3 = (random.randint(1,255),random.randint(1,255),random.randint(1,255))
"""
ANCHO REAL APROX=760
ALTO REAL APROX =500   -70 del draw.line del piso.
30 posiciones
"""