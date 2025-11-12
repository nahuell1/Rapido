#! /usr/bin/env python
#=================================Imports=======================================
import os, random, sys, math
import pygame
from pygame.locals import *
from pygame.mixer import *
from configuracion import *
from funcionesVACIAS import *
from extras import *
from menu import *
#===============================================================================
#Funcion principal
def main():
        #Centrar la ventana y despues inicializar pygame
        os.environ["SDL_VIDEO_CENTERED"] = "1"
        pygame.init()
        #pygame.mixer.init()

        #Preparar la ventana
        pygame.display.set_caption("Rapido...")
        screen = pygame.display.set_mode((ANCHO, ALTO))

#===========================Sound===============================================
        soundBack= pygame.mixer.Sound('data/sound/fondo.wav')
        soundBack.play()
#=======================Inicializacion==========================================
        #tiempo total del juego
        gameClock = pygame.time.Clock()
        totaltime = 0
        segundos = TIEMPO_MAX
        fps = FPS_inicial
        puntos = 0
        candidata = ""
        letrasEnPantalla = []
        posiciones = []
        listaNombres=[]
        nuevaLista=[] #NUEVO: Sirve para quitar(), esValida y procesar()
        vidas = CANTIDAD_DE_VIDAS    #NUEVO: Inicio vidas

        archivo= open("nombres.txt","r")
        for linea in archivo.readlines():
            listaNombres.append(linea[0:-1].lower())

        dibujar(screen, candidata, letrasEnPantalla, posiciones, puntos,segundos,vidas)
        seguirJugando=True  #NUEVO: Controla el final del juego
        while segundos > fps/1000 and seguirJugando==True:
        # 1 frame cada 1/fps segundos

            totaltime += gameClock.get_time()
            if True:
                if segundos<TIEMPO_MAX/3:
                	fps = 3
                elif segundos<TIEMPO_MAX/4:
                    fps = 5                  #NUEVO: Aumenta la velocidad del juego dependiendo del tiempo
                elif segundos<TIEMPO_MAX/2:
                    fps = 2
                elif segundos<TIEMPO_MAX:
                    fps = 1

            #Buscar la tecla apretada del modulo de eventos de pygame
            for e in pygame.event.get():

                #QUIT es apretar la X en la ventana
                if e.type == QUIT:
                    pygame.quit()
                    return()

                #Ver si fue apretada alguna tecla
                if e.type == KEYDOWN:
                    letra = dameLetraApretada(e.key)
                    candidata += letra
                    if e.key == K_ESCAPE:
                        pygame.display.quit()
                        sys.exit()
                    if e.key == K_BACKSPACE:
                        candidata = candidata[0:len(candidata)-1].lower()
                    if e.key == K_RETURN:
                        c= procesar(candidata,letrasEnPantalla,posiciones,segundos,nuevaLista)
                        if c==0:     #NUEVO: inicializo "c" para determinar si quito una vida o sumo los puntos
                            vidas=vidas-1
                        else:
                            puntos=puntos+c
                        if vidas==0:
                            seguirJugando=False #NUEVO: Si el jugador se queda sin vidas, detengo el juego
                        candidata = ""

            segundos = TIEMPO_MAX - pygame.time.get_ticks()/1000

            if segundos<1:
                vidas=0                  #NUEVO: Si el jugador se queda sin tiempo, detengo el juego
                seguirJugando=False

            #Limpiar pantalla anterior
            screen.fill(COLOR_FONDO)
            #Dibujar de nuevo todo
            dibujar(screen, candidata, letrasEnPantalla, posiciones, puntos, segundos,vidas)
            pygame.display.flip()
            actualizar(letrasEnPantalla, posiciones, listaNombres,nuevaLista)

#=============================GAME OVER=========================================
        while 1:
            #Esperar el QUIT del usuario
            for e in pygame.event.get():
                if e.type == QUIT:
                    pygame.quit()
                    return

#Programa Principal ejecuta Main
'''losNombres = []'''
if __name__ == "__main__":
    main()
