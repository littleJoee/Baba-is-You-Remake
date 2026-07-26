import pygame, sys
from pygame.locals import *

from scripts.util import load_image
class Editor:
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

        self.object_map = {}
        self.click = False

    def run(self):
        while True:
            self.screen.fill(0, 0, 0)

            mx, my = pygame.mouse.get_pos()

            # event handler
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0,0))
            pygame.display.update()
            self.clock.tick(60)

Editor().run()
