import pygame, sys
from pygame.locals import *

from scripts.entity import Player, Flag, Wall, Universal_list
from scripts.util import load_image

# TODO: baba should be bound to the screen

class Game:
    def __init__(self):
        pygame.init()

        pygame.display.set_caption("Baba is you demake")
        self.screen = pygame.display.set_mode((640, 480))
        self.display = pygame.Surface((320, 240))

        self.clock = pygame.time.Clock() 

        self.tile_size = 16
        self.movement = [False, False, False, False]
        self.reset = [False, False, False, False]
        self.direction = pygame.math.Vector2()
        self.player_pos = [0, 0]
        self.is_moving = False
        self.timer = 0

        self.assets = {
            'baba/up': load_image('baba/up.png'),
            'baba/side': load_image('baba/side.png'),
            'baba/down': load_image('baba/down.png'),
            'flag/idle': load_image('flag/idle.png'),
            'wall/idle': load_image('wall/wall.png'),
            'box/idle': load_image('box/box.png'),
        }

        self.list = Universal_list(self)
        self.player = Player(self, [80, 80], [16, 16])
        self.flag = Flag(self, [16, 16], [16, 16])
        self.wall  = Wall(self, [96, 96], 'wall')

    def run(self):
        self.timer = 0
        while True:
            self.display.fill((0, 0, 0))


            self.flag.update(self.is_moving, self.player.rect(), [0, 0])
            self.flag.render(self.display)

            self.wall.update(self.is_moving)
            self.wall.render(self.display)

            self.player.update(self.is_moving, (self.movement[1] - self.movement[0], self.movement[3] - self.movement[2]))
            self.player.render(self.display)
            # print(self.list.rects_around(self.player.pos))

            self.list.clear()

            # event handler
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == KEYDOWN:
                    if event.key == K_UP:
                        self.movement[2] = True
                        self.is_moving = True
                    if event.key == K_DOWN:
                        self.movement[3] = True
                        self.is_moving = True
                    if event.key == K_LEFT:
                        self.movement[0] = True
                        self.is_moving = True
                    if event.key == K_RIGHT:
                        self.movement[1] = True
                        self.is_moving = True
                if event.type == KEYUP:
                    if event.key == K_UP:
                        self.movement[2] = False
                    if event.key == K_DOWN:
                        self.movement[3] = False
                    if event.key == K_LEFT:
                        self.movement[0] = False
                    if event.key == K_RIGHT:
                        self.movement[1] = False
            if self.movement == False:
                self.is_moving = False

            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0,0))
            pygame.display.update()
            self.clock.tick(60)


Game().run()