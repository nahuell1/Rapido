#============================Imports============================================
import pygame
import random
from pygame.locals import *
from configuracion import *
from funcionesVACIAS import *
from menu import Menuu
from principal import *
#==============================Sounds===========================================
pygame.mixer.init()
soundpierde= pygame.mixer.Sound('data/sound/no.wav')
soundgana = pygame.mixer.Sound('data\sound\cheer.wav')
soundBack= pygame.mixer.Sound('data/sound/fondo.wav')
#==========================Funcion dameLetraApretada============================
def dameLetraApretada(key):
    if key == K_a:
        return("a")
    elif key == K_b:
        return("b")
    elif key == K_c:
        return("c")
    elif key == K_d:
        return("d")
    elif key == K_e:
        return("e")
    elif key == K_f:
        return("f")
    elif key == K_g:
        return("g")
    elif key == K_h:
        return("h")
    elif key == K_i:
        return("i")
    elif key == K_j:
        return("j")
    elif key == K_k:
        return("k")
    elif key == K_l:
        return("l")
    elif key == K_m:
        return("m")
    elif key == K_n:
        return("n")
    elif key == K_o:
        return("o")
    elif key == K_p:
        return("p")
    elif key == K_q:
        return("q")
    elif key == K_r:
        return("r")
    elif key == K_s:
        return("s")
    elif key == K_t:
        return("t")
    elif key == K_u:
        return("u")
    elif key == K_v:
        return("v")
    elif key == K_w:
        return("w")
    elif key == K_x:
        return("x")
    elif key == K_y:
        return("y")
    elif key == K_z:
        return("z")
    elif key == K_SPACE:
       return(" ")
    else:
        return("")
#=======================Funcion escribirEnPantalla==============================
def escribirEnPantalla(screen, palabra, posicion, tamano, color):
    defaultFont= pygame.font.Font( pygame.font.get_default_font(), tamano)
    ren = defaultFont.render(palabra, 1, color)
    screen.blit(ren, posicion)
#===========================Funcion dibujar=====================================
def dibujar(screen, candidata, listaNombres, posiciones, puntos, segundos,vidas):
    defaultFont= pygame.font.Font( pygame.font.get_default_font(), TAMANNO_LETRA)
    candidataFont= pygame.font.Font( pygame.font.get_default_font(), TAMANNO_LETRA+15)#Nueva fuente mas grande para la candidata

    fondo=pygame.image.load('wall4.jpg').convert() #NUEVO: cargar y blitear fondo
    screen.blit(fondo,(0,0))
    #Linea del piso
    pygame.draw.line(screen, (255,255,255), (0, ALTO-70) , (ANCHO, ALTO-70), 5)

    ren1 = candidataFont.render(candidata, 1, COLOR_TEXTO)#
    ren2 = defaultFont.render("Puntos: " + str(puntos), 1, COLOR_TEXTO)
    if(segundos<15):
        ren3 = defaultFont.render("Tiempo: " + str(int(segundos)), 1, COLOR_TIEMPO_FINAL)
    else:
        ren3 = defaultFont.render("Tiempo: " + str(int(segundos)), 1, COLOR_TEXTO)

    for i in range(len(listaNombres)):
            screen.blit(defaultFont.render(listaNombres[i], 1,COLOR_LETRAS), posiciones[i])


    screen.blit(ren1, (170, 550))
    screen.blit(ren2, (680, 10))
    screen.blit(ren3, (10, 10))
#==========================BLIT VIDAS/ERRORES===================================
    Xfont= pygame.font.Font(pygame.font.get_default_font(),70)
    advertenciafont=pygame.font.Font(pygame.font.get_default_font(),40) #NUEVO: Creacion de 3 fuentes adicionales para cambiar tamaÃƒÆ’Ã‚Â±o de letra
    perdistefont=pygame.font.Font(pygame.font.get_default_font(),50)
    if vidas==4:
        screen.blit(Xfont.render("X",1,(255,0,0)),(560,539))
    elif vidas==3:
        screen.blit(Xfont.render("X",1,(255,0,0)),(560,539))
        screen.blit(Xfont.render("X",1,(255,0,0)),(610,539))
    elif vidas==2:
        screen.blit(Xfont.render("X",1,(255,0,0)),(560,539))
        screen.blit(Xfont.render("X",1,(255,0,0)),(610,539))
        screen.blit(Xfont.render("X",1,(255,0,0)),(660,539))
    elif vidas==1:
        screen.blit(Xfont.render("X",1,(255,0,0)),(560,539))
        screen.blit(Xfont.render("X",1,(255,0,0)),(610,539))
        screen.blit(Xfont.render("X",1,(255,0,0)),(660,539))
        screen.blit(Xfont.render("X",1,(255,0,0)),(710,539))
        screen.blit(advertenciafont.render("Un error mas y perderas.",1,(255,255,255)),(155,10))
    if ((int(segundos)==0) and (int(puntos)==0)):
        soundBack.stop()
        soundpierde.play(1)
        screen.blit(Xfont.render("X X X X X",1,(255,0,0)),(260,300))
        screen.blit(perdistefont.render("GAME OVER, tu puntaje: "+str(puntos),1,(51,0,0)),(90,200))
    elif ((int(segundos)==0) and (int(puntos)>0)):
        soundBack.stop()
        soundgana.play()
        screen.blit(perdistefont.render("GAME OVER, tu puntaje: "+str(puntos),1,(51,0,0)),(90,200))
    elif (vidas==0):
        soundBack.stop()
        soundpierde.play(1)
        screen.blit(Xfont.render("X X X X X",1,(255,0,0)),(260,300))
        screen.blit(perdistefont.render("GAME OVER, tu puntaje: "+str(puntos),1,(51,0,0)),(90,200))
