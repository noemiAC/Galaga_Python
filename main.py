import pygame
from screenGame import ScreenGame
from screenResult import ScreenResult
from menu import Menu
# init:
pygame.init()  # <--- recrear el contenido de pantalla
screen = pygame.display.set_mode((800, 600))  # <--- crear una pantalla 800 x 600
pygame.display.set_caption("Galaga Refactorized - Revenge of Bombs")  # título

sg = ScreenGame(screen)
menu = Menu(screen) # objeto de la clase menu
sr = None
show_finish = True
show_menu = True # bool que indica si debo mostrar el menu o no

while True:
    sg.clock.tick(25)
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            sg.set_finished(True)
    sg.screen.fill((0, 0, 0))  # pintar el fondo 0,0,0
    if show_menu: # si esto es verdadero
        menu.update() # update de menu
        menu.draw() # draw de menu
        menu.events() # detectar si hubo algun click
        if menu.get_menu_finished(): # si hemos hecho click en el boton
            show_menu = False # false
    else:
        if sg.player.is_alive():
            sg.bg.update(sg.screen)
            sg.playGame()
        if not sg.player.is_alive() and show_finish == True:
            # print('Score final: ' + str(self.score_number))
            sg.set_finished(True)
            show_finish = False
            sr = ScreenResult(800, 600, False, score=sg.get_score())
        if sg.get_score() == 1000:
            sr = ScreenResult(800, 600, True, score=sg.get_score())
            sg.set_finished(True)
            show_finish = False
        if not show_finish:
            sr.draw(screen) # ganar o perder
    pygame.display.update()
