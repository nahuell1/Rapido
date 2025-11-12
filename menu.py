
from principal import *
import pygame
from pygame.locals import *

if not pygame.display.get_init():
    pygame.display.init()

if not pygame.font.get_init():
    pygame.font.init()

pygame.display.set_caption("Rapido... (Menu principal)")

class Menu:
    lista = []
    pola = []
    rozmiar_fontu = 32
    font_path = 'data/coders_crux/coders_crux.ttf'
    font = pygame.font.Font
    dest_surface = pygame.Surface
    ilosc_pol = 0
    kolor_tla = (51,51,51)
    kolor_tekstu =  (255, 255, 153)
    kolor_zaznaczenia = (153,102,255)
    pozycja_zaznaczenia = 0
    pozycja_wklejenia = (0,0)
    menu_width = 0
    menu_height = 0
    pygame.mixer.init()


    class Pole:
        tekst = ''
        pole = pygame.Surface
        pole_rect = pygame.Rect
        zaznaczenie_rect = pygame.Rect

    def move_menu(self, top, left):
        self.pozycja_wklejenia = (top,left)

    def sonido(self): #Funcion para sonido
        self.sound = pygame.mixer.Sound( "data\sound\intro.wav" ) #Elegimos el sonido
        self.sound.play(-1) #Reproduce. Argumento -1 repite infinitas veces

    def set_colors(self, text, selection, background):
        self.kolor_tla = background
        self.kolor_tekstu =  text
        self.kolor_zaznaczenia = selection

    def set_fontsize(self,font_size):
        self.rozmiar_fontu = font_size

    def set_font(self, path):
        self.font_path = path

    def get_position(self):
        return self.pozycja_zaznaczenia

    def init(self, lista, dest_surface):
        self.lista = lista
        self.dest_surface = dest_surface
        self.ilosc_pol = len(self.lista)
        self.stworz_strukture()

    def draw(self,przesun=0):
        if przesun:
            self.pozycja_zaznaczenia += przesun
            if self.pozycja_zaznaczenia == -1:
                self.pozycja_zaznaczenia = self.ilosc_pol - 1
            self.pozycja_zaznaczenia %= self.ilosc_pol
        menu = pygame.Surface((self.menu_width, self.menu_height))
        menu.fill(self.kolor_tla)
        zaznaczenie_rect = self.pola[self.pozycja_zaznaczenia].zaznaczenie_rect
        pygame.draw.rect(menu,self.kolor_zaznaczenia,zaznaczenie_rect)

        for i in range(self.ilosc_pol):
            menu.blit(self.pola[i].pole,self.pola[i].pole_rect)
        self.dest_surface.blit(menu,self.pozycja_wklejenia)
        return self.pozycja_zaznaczenia

    def stworz_strukture(self):
        przesuniecie = 0
        self.menu_height = 0
        self.font = pygame.font.Font(self.font_path, self.rozmiar_fontu)
        for i in range(self.ilosc_pol):
            self.pola.append(self.Pole())
            self.pola[i].tekst = self.lista[i]
            self.pola[i].pole = self.font.render(self.pola[i].tekst, 1, self.kolor_tekstu)

            self.pola[i].pole_rect = self.pola[i].pole.get_rect()
            przesuniecie = int(self.rozmiar_fontu * 0.2)

            height = self.pola[i].pole_rect.height
            self.pola[i].pole_rect.left = przesuniecie
            self.pola[i].pole_rect.top = przesuniecie+(przesuniecie*2+height)*i

            width = self.pola[i].pole_rect.width+przesuniecie*2
            height = self.pola[i].pole_rect.height+przesuniecie*2
            left = self.pola[i].pole_rect.left-przesuniecie
            top = self.pola[i].pole_rect.top-przesuniecie

            self.pola[i].zaznaczenie_rect = (left,top ,width, height)
            if width > self.menu_width:
                    self.menu_width = width
            self.menu_height += height
        x = self.dest_surface.get_rect().centerx - self.menu_width / 2
        y = self.dest_surface.get_rect().centery - self.menu_height / 2
        mx, my = self.pozycja_wklejenia
        self.pozycja_wklejenia = (x+mx, y+my)

def Menuu():
    if __name__ == "__main__":
        os.environ["SDL_VIDEO_CENTERED"] = "1"
        import sys
        surface = pygame.display.set_mode((800,600)) #0,6671875 and 0,(6) of HD resoultion
        surface.fill((51,51,51))
        '''First you have to make an object of a *Menu class.
        *init take 2 arguments. List of fields and destination surface.
        Then you have a 4 configuration options:
        *set_colors will set colors of menu (text, selection, background)
        *set_fontsize will set size of font.
        *set_font take a path to font you choose.
        *move_menu is quite interseting. It is only option which you can use before
        and after *init statement. When you use it before you will move menu from
        center of your surface. When you use it after it will set constant coordinates.
        Uncomment every one and check what is result!
        *draw will blit menu on the surface. Be carefull better set only -1 and 1
        arguments to move selection or nothing. This function will return actual
        position of selection.
        *get_postion will return actual position of seletion. '''
        menu = Menu()#necessary
        #menu.set_colors((255,255,255), (0,0,255), (0,0,0))#optional
        menu.set_fontsize(64)
        #menu.set_font('data/couree.fon')#optional
        #menu.move_menu(100, 99)#optional
        menu.init(['Jugar','Creditos','Salir'], surface)#necessary
        #menu.move_menu(0, 0)#optional
        menu.draw()#necessary
        menu.sonido()


        pygame.key.set_repeat(199,69)#(delay,interval)
        pygame.display.update()
        while 1:
            for event in pygame.event.get():
                if event.type == KEYDOWN:
                    if event.key == K_UP:
                        menu.draw(-1) #here is the Menu class function
                    if event.key == K_DOWN:
                        menu.draw(1) #here is the Menu class function
                    if event.key == K_RETURN:
                        if menu.get_position() == 2:#here is the Menu class function
                            pygame.mixer.stop()
                            pygame.display.quit()
                            sys.exit()
                        if menu.get_position() == 0: #Si hace enter en la posicion "JUGAR" entra a "main()"
                            pygame.mixer.stop()
                            main()

                        if menu.get_position() == 1: #Si hace enter en la posicion "Creditos" entra a "creditos()"
                            creditos()
                    if event.key == K_ESCAPE:
                        pygame.mixer.stop()
                        pygame.display.quit()
                        sys.exit()
                    pygame.display.update()
                elif event.type == QUIT:
                    pygame.mixer.stop()
                    pygame.display.quit()
                    pygame.quit()
                    sys.exit()
            pygame.time.wait(8)

'''losNombres = []'''
Menuu() #Esto hace que CORRER este archivo, ejecute "Menuu()" (el menu principal)