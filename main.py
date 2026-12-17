import pygame
pygame.init()

#Fenster
RESOLUTION = (1024,768)  # Breite, Hoehe in Pixel
screen = pygame.display.set_mode(RESOLUTION)   


#Player
player = pygame.Rect(0, 0, 100, 100)

#Game loop
while True: 

    # 1. Ereignisse: Wurde das Fenster geschlossen?
    for ereignis in pygame.event.get():
        if ereignis.type == pygame.QUIT:
            exit()
    
    #Rendern
    screen.fill ((255, 255, 255))
    pygame.draw.rect(screen, (0, 255, 255) ,player)
    pygame.display.flip()
    