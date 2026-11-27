VERSION = "0.4"

try:
    import sys
    import Ball
    import os
    import getopt
    import pygame as pg
    from socket import *
    from pygame.locals import *
except ImportError, err:
    print(f"couldn't load module. {err}")
    sys.exit(2)

main_dir = os.path.split(os.path.abspath(__file__))[0]
data_dir = os.path.join(main_dir, "data")

def load_png(name): # Loads an image from the data folder given the name "name" 
    fullname = os.path.join(data_dir, name)
    try: 
        image = pg.image.load(fullname)
        if image.get_alpha is None:
            image.convert()
        else:
            image.convert_alpha()
    except FileNotFoundError:
        print(f"Cannot load image: {fullname}") 
    
    return image, image.get_rect()

def load_sound(name): #loads a sound file from folder data with name "name" 
    class NoneSound:
        def play(self):
            pass

    if not pg.mixer or not pg.mixer.get_init():
        return NoneSound()

    fullname = os.path.join(data_dir, name)
    sound = pg.mixer.Sound(fullname)

    return sound



def main():
    pg.init()
    #Set size of the screen and the name of the program
    screen = pg.display.set_mode((1080,800))
    pg.display.set_caption("Pong")

    #Set the backgorund to black
    background = pg.Surface(screen.get_size())
    background = background.convert()
    background.fill((0, 0, 0))


    #initialize ball
    speed = 10
    ball = Ball.Ball(0,0,(0.47,speed))


    ballsprite = pg.sprite.Group(ball)

    #Render the objects into the background 
    screen.blit(background, (0, 0))
    pg.display.flip()

    #set clock for tick updates
    clock = pg.time.Clock()

    while True:
        #set tick updates at 60
        clock.tick(60)

        for event in pg.event.get():
            if event.type == QUIT: #If the user presses the close button clos e the program
                return
            elif event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE: #If the user presses the escape button close the program
                return

        # update the objects and the screen
        screen.blit(background, ball.rect, ball.rect)
        ballsprite.update()
        ballsprite.draw(screen)
        pg.display.flip()

if __name__ == '__main__': main()
