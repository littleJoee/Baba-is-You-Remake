import pygame, json, sys
from pygame.locals import *

from scripts.entity import PhysicsEntity
from scripts.util import load_image

# TODO: baba should be bound to the screen


class BabaEngine:
    def __init__(self):
        self.entities = []
        self.rules = {}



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
        self.is_moving = False
        self.timer = 0
        self.win = False

        self.assets = {
            'baba/up': load_image('baba/up.png'),
            'baba/side': load_image('baba/side.png'),
            'baba/down': load_image('baba/down.png'),
            'baba/idle': load_image('baba/side.png'), # level editor needs symmetry with naming baba and objects 
            'flag/idle': load_image('flag/idle.png'),
            'wall/idle': load_image('wall/wall.png'),
            'box/idle': load_image('box/box.png'),
        }

        self.rules = {
            'you': 'baba',
            'push': 'box',
            'stop': 'wall',
            'win': 'flag'
        }

        self.entities = []
        self.level = 0

        map_data = self.open_map(self.level)
        self.load_level(map_data)

    def load_level(self, map_data):
        self.entities = []
        for tile_pos in map_data:
            self.entities.append(PhysicsEntity(self, map_data[tile_pos]['pos'], map_data[tile_pos]['type']))

    def open_map(self, filename : str):
        with open('maps/' + str(filename) + '.json', 'r') as file:
            loaded_data = json.load(file)
        return loaded_data

    def default_map(self):
        self.entities.append(PhysicsEntity(self, [16, 16], 'flag'))
        self.entities.append(PhysicsEntity(self, [96, 96], 'box'))
        self.entities.append(PhysicsEntity(self, [32, 96], 'box'))
        self.entities.append(PhysicsEntity(self, [64, 96], 'wall'))
        self.entities.append(PhysicsEntity(self, [80, 80], 'baba', 'side'))

        print(self.entities)

    def check_win(self):
        for entity in self.entities:
            if entity.has_property('you'):
                for other in self.entities:
                    if other.has_property('win'):
                        if entity.pos == other.pos:
                            return True
        return False

    def run(self):
        while True:
            self.display.fill((0, 0, 0))
            dx, dy = 0, 0
            self.timer = max(0, self.timer - 1)

            if self.check_win():
                if self.level == 3:
                    pygame.quit()
                    sys.exit()
                self.level = min(self.level + 1, 3)
                print(self.level)
                self.load_level(self.open_map(self.level))

            # event handler
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE) :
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


            dx = self.movement[1] - self.movement[0]
            dy = self.movement[3] - self.movement[2]

            # helper for easy lookup of coordinates
            dict_map = {}
            for entity in self.entities:
                dict_map[str(entity.pos[0]) + ';' + str(entity.pos[1])] = entity.e_type

            # updating objects in list
            if( dy != 0 or dx != 0) and self.timer == 0:
                self.timer = 10
                for entity in self.entities:
                    if entity.e_type == 'baba':
                        entity.try_move(dx, dy, dict_map)

            for entity in self.entities:
                entity.render(self.display)
                            

            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0,0))
            pygame.display.update()
            self.clock.tick(60)


Game().run()