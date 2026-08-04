import pygame
import sys
import json

from pygame.locals import *

from scripts.util import load_image



class Tilemap:
    def __init__(self, assets: dict):
        self.assets = assets
        self.tile_size = 16
        self.tilemap = {}

    def save(self, data):
        # write the tilemap data into a json in the map folder
        pass

    def render(self, surf):
        if not self.tilemap:
            return
        for tile in self.tilemap:
            surf.blit(self.assets[self.tilemap[tile]['type']], self.tilemap[tile]['pos'])

class Editor:
    def __init__(self):
        
        pygame.init()

        pygame.display.set_caption("Level Editor - Baba is you demake")
        self.screen = pygame.display.set_mode((640, 480))
        self.display = pygame.Surface((320, 240))

        self.clock = pygame.time.Clock() 

        self.movement = [False, False, False, False]
        self.reset = [False, False, False, False]
        self.direction = pygame.math.Vector2()
        self.player_pos = [0, 0]
        self.is_moving = False
        self.timer = 0

        self.RENDER_SCALE = 2.0

        self.assets = {
            'baba/side': load_image('baba/side.png'),
            'flag/idle': load_image('flag/idle.png'),
            'wall/idle': load_image('wall/wall.png'),
            'box/idle': load_image('box/box.png'),
        }

        self.tile_list = list(self.assets)
        self.type_num = 0
        self.object_map = {}
        self.clicking = False
        self.right_clicking = False

        self.tilemap = Tilemap(self.assets)

    def run(self):
        while True:
            self.display.fill((0, 0, 0))

            print(self.type_num)

            mpos = pygame.mouse.get_pos()
            mpos = (mpos[0] / self.RENDER_SCALE, mpos[1] / self.RENDER_SCALE)
            # cord of the mouse in terms of tile system
            tile_pos = (int(mpos[0] // 16) * 16, int(mpos[1] // 16) * 16)


            current_tile_img = self.assets[self.tile_list[self.type_num]].copy()
            current_tile_img.set_alpha(100)

            if self.clicking:
                img_type = self.tile_list[self.type_num]
                self.tilemap.tilemap[str(tile_pos[0]) + ';' + str(tile_pos[1])] = {'type': img_type, 'pos': tile_pos}

            if self.right_clicking:
                dict_pos = str(tile_pos[0]) + ';' + str(tile_pos[1])
                if dict_pos in self.tilemap.tilemap:
                    del self.tilemap.tilemap[dict_pos]
            self.tilemap.render(self.display)

            self.display.blit(current_tile_img, tile_pos)

            # event handler
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        self.clicking = True
                    if event.button == 3:
                        self.right_clicking = True
                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                        self.clicking = False
                    if event.button == 3:
                        self.right_clicking = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.type_num = (self.type_num - 1) % len(self.tile_list)
                    elif event.key == pygame.K_RIGHT:
                        self.type_num = (self.type_num + 1) % len(self.tile_list)
    
    

            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0,0))
            pygame.display.update()
            self.clock.tick(60)

Editor().run()
