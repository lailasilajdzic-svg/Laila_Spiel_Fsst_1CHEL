import pygame
pygame.init()

#Fenster
RESOLUTION = WIDTH, HEIGHT = (1024, 768) #Breite und Heoche in Pixel
screen = pygame.display.set_mode(RESOLUTION)   


#Player
w, h = 200, 200
player = pygame.Rect((WIDTH-w)//2, (HEIGHT-h)//2, w, h)

#Game loop
while True: 

    # 1. Ereignisse: Wurde das Fenster geschlossen?
    for ereignis in pygame.event.get():
        if ereignis.type == pygame.QUIT:
            exit()
    
    #Rendern
    screen.fill ((255, 255, 255))
    pygame.draw.rect(screen, (200, 215, 255) ,player)
    pygame.display.flip()
    