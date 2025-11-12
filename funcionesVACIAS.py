#============================-Imports-==========================================
from principal import *
from configuracion import *
import pygame
from pygame.locals import *
from pygame.mixer import *
import random
import math
from menu import *
#==================================-Mixer-======================================
pygame.mixer.init()
soundcorrecto = pygame.mixer.Sound('data\sound\correct.wav')
sounderror = pygame.mixer.Sound('data\sound\wrong.wav')
soundtoasty = pygame.mixer.Sound('data/sound/toasty.wav')
#==============================-Funcion esta-===================================
def esta(letra,palabra):
    for i in palabra:
        if letra==i:    #Tambien funciona con elementos y listas
            return True
    return False
#==========================-Funcion actualizar.=================================
def actualizar(LetrasEnPantalla, posiciones, ListaNombres,nuevaLista):
    if len(LetrasEnPantalla)==0:  #Si la lista esta vacia pone la primer palabra
        palabra=list(nuevoNombre(ListaNombres))    #"palabra" es una lista con las letras del nombre elegido de la lista de nombres
        '''losNombres.append(palabra)
        print(losNombres)'''
        nuevaLista=deListaAStr(palabra,nuevaLista) #"nuevaLista" es una lista AUXILIAR con las palabras elegidas de la lista de nombres
        x=damePosiciones(800,palabra)              #"x" contiene las posiciones en las que se ubicaran las letras de "palabra" en X sin pisarse
        for i in range (len(palabra)):
            LetrasEnPantalla.append(palabra[i])    #Agrega las letras de "palabra" en la lista que se imprimirÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ en la pantalla
            posiciones.append(Punto(x[i],0))       #Agrega las posiciones creadas para que no se pisen de las letras en X usando la funcion "Punto"
    else:
        for j in range(len(posiciones)-1,-1,-1):
            if posiciones[j][1]+TAMANNO_LETRA<520: #Si la palabra no se cae al bajar un escalon...
                posiciones[j]=Punto(posiciones[j][0],posiciones[j][1]+TAMANNO_LETRA-3)#Baja ese escalon
            else:                                                                       #Sino
                LetrasEnPantalla.pop(j)                                                 #Borra la palabra que sobrepasa la linea
                posiciones.pop(j)                                                       #Tambien las posiciones
                if len(nuevaLista)>30:#30 son la cantidad de palabras que entran en la pantalla
                    nuevaLista.pop(0)                                                   #Y tambien borra esa palabra de la lista auxiliar
        palabra=list(nuevoNombre(ListaNombres))
        '''losNombres.append(palabra)
        print(losNombres)'''

        nuevaLista=deListaAStr(palabra,nuevaLista)
        x=damePosiciones(800,palabra)
        for i in range (len(palabra)):
                LetrasEnPantalla.append(str(palabra[i]))
                posiciones.append(Punto(x[i],0))
#========================Funcion deListaAStr-===================================
def deListaAStr(lista, nuevaLista):
    cadena=""
    for i in lista:
        cadena=cadena+i           #Funcion que transforma una lista de letras a un string y lo aÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â±ade a "nuevaLista
    nuevaLista.append(cadena)
    return nuevaLista
#=================-Funcion para que no se pisen las letras-=====================
def damePosiciones(ANCHOtotal, palabra):
    misX=[]
    for i in range(1,ANCHOtotal-40,25):
        misX.append(i)                  #Funcion que da las posiciones RANDOM de las letras en X para que no se pisen
    random.shuffle(misX)
    return misX[0:len(palabra)]
#==================-Funcion para elegir un nombre al azar-======================
def nuevoNombre(listaNombres):
    indice=random.randint(0,len(listaNombres)-1)
    return listaNombres[indice]
#=====================-Funcion contarCaracteres-================================
def contarCaracteres(listaDeStr,finDeLista):
    suma=0
    for i in range(finDeLista):        #Funcion que sirve para quitar las palabras acertadas de la pantalla sin quitar otras letras
        suma=suma+len(listaDeStr[i])
    return suma
#================-Funcion para sacar las palabras acertadas-====================
def quitar(candidata, letrasEnPantalla, posiciones,nuevaLista):
    c=0
    for i in nuevaLista:
        if i==candidata:
            nuevaLista[c]="" #Si hago pop, cambio el len de "nuevaLista", por lo tanto solo le quito el contenido
            x=contarCaracteres(nuevaLista,c) #"x" es la cantidad de letras anteriores a las letras de "candidata"
            for f in range(len(candidata)):  #Borro el len de "candidata" de "letrasEnPantalla" y "posiciones"
                letrasEnPantalla.pop(x)
                posiciones.pop(x)
        c=c+1
#=================-Funcion que verifica si la candidata es valida-==============
def esValida(candidata,letrasEnPantalla,nuevaLista):
    if esta(candidata,nuevaLista)==False:
        return False
    else:
        for x in candidata:
            if esta(x,letrasEnPantalla)==False:
                return False
    return True
#======================-Devuelve los puntos respectivos-========================
def Puntos(candidata,segundos):
    suma=0
    vocales="aeiou"
    dificil="jkqwxyz"
    conso="bcdfghlmnprstv"
    for i in candidata:
        if i in vocales:
            suma=suma+1
        if i in dificil:
            suma=suma+5
        if i in conso:
            suma=suma+2
    if (suma>20):
        soundtoasty.play()
    if (segundos<=15): #Si hay 15 segundos o menos, las palabras valen el doble
        return suma*2
    else:
        return suma
#===============================================================================
#-Funcion que procesa, devuelve los puntos, reproduce sonidos y llama a quitar-=
def procesar(candidata, letrasEnPantalla,posiciones,segundos,nuevaLista):

    if esValida(candidata,letrasEnPantalla,nuevaLista):
        quitar(candidata,letrasEnPantalla,posiciones,nuevaLista)
        soundcorrecto.play()
        return Puntos(candidata,segundos)  #Devuelve los puntos si es valida
    else:
        sounderror.play()
    return 0 #Devuelve 0 si no es valida
#==================================-Creditos-===================================
def creditos():
        #Centrar la ventana y despues inicializar pygame
        os.environ["SDL_VIDEO_CENTERED"] = "1"
        pygame.init()
        #pygame.mixer.init()

        #Preparar la ventana
        defaultFont= pygame.font.Font( pygame.font.get_default_font(), TAMANNO_LETRA+12)
        pygame.display.set_caption("Rapido...")
        screen = pygame.display.set_mode((ANCHO, ALTO))
        fondo=pygame.image.load('wall4.jpg').convert()
        screen.blit(fondo,(0,0))

        screen.blit(defaultFont.render("Trabajo practico final.", 1, COLOR_RANDOM3), (20,ALTO/2-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12))

        screen.blit(defaultFont.render("Docentes:", 1, COLOR_RANDOM1), (20,ALTO/2-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12))

        screen.blit(defaultFont.render("Patricia Bagnes", 1, COLOR_RANDOM2), (20,ALTO/2-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12))

        screen.blit(defaultFont.render("Leonor Gutierrez", 1, COLOR_RANDOM3), (20,ALTO/2-TAMANNO_LETRA-12-TAMANNO_LETRA-12-TAMANNO_LETRA-12))

        screen.blit(defaultFont.render("Alumnos:", 1, COLOR_RANDOM1), (20,ALTO/2-TAMANNO_LETRA-12))

        screen.blit(defaultFont.render(creadores[0], 1, COLOR_RANDOM2), (20,ALTO/2))                 #Blitear todas las lineas

        screen.blit(defaultFont.render(creadores[1], 1, COLOR_RANDOM3), (20,ALTO/2+TAMANNO_LETRA+12))