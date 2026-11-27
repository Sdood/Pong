import pygame as pg
import math
import main 

class Ball(pg.sprite.Sprite):
    def __init__(self, x, y, vector):
        pg.sprite.Sprite.__init__(self)
        self.image, self.rect = main.load_png("Ball.png")
        screen = pg.display.get_surface()
        self.area = screen.get_rect()
        self.vector = vector
        self.hit = 0

    def update(self):
        newpos = self.calcnewpos(self.rect, self.vector)
        self.rect = newpos
        (angle, z) = self.vector

        #Check if the ball has hit any walls/ceiling/floor
        if not self.area.contains(newpos):
            tl = not self.area.collidepoint(newpos.topleft)
            tr = not self.area.collidepoint(newpos.topright)
            bl = not self.area.collidepoint(newpos.bottomleft)
            br = not self.area.collidepoint(newpos.bottomright)
            if tr and tl or (br and bl): # if floor or ceiling ivert the angle 
                angle = -angle
            if tr and br: # if right wall bounce off it 
                angle = math.pi - angle
            if tl and bl: # if left wall bounce off it 
                angle = math.pi - angle

        #store the new angle 
        self.vector = (angle,z)

    def calcnewpos(self,rect,vector):
        (angle,z) = vector
        (dx,dy) = (z*math.cos(angle),z*math.sin(angle))
        return rect.move(dx,dy)