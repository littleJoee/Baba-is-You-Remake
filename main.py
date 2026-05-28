import pygame, sys
from pygame.locals import *

from scripts.entity import Player, PhysicsEntity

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
            'player': pygame.image.load('images/baba.png'),
            'flag': pygame.image.load('images/flag.png'),
        }

        self.player = Player(self, [50, 50], [16, 16])

    def get_input(self):            
        keys = pygame.key.get_pressed()
        if keys[K_UP]:
            self.movement[2] = True
            self.is_moving = True
        elif keys[K_DOWN]:
            self.movement[3] = True
            self.is_moving = True
        elif keys[K_LEFT]:
            self.movement[0] = True
            self.is_moving = True
        elif keys[K_RIGHT]:
            self.movement[1] = True
            self.is_moving = True
        else:
            self.is_moving = False
            self.movement = [False, False, False, False]


    def run(self):
        self.timer = 0
        while True:
            self.display.fill((0, 0, 0))

            self.player.update(self.is_moving, (self.movement[1] - self.movement[0], self.movement[3] - self.movement[2]))
            self.player.render(self.display)

            # event handler
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.get_input()

            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0,0))
            pygame.display.update()
            self.clock.tick(60)


Game().run()