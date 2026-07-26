import pygame

NEIGHOUR_OFFSETS = [(-1, 0), (0, -1), (1, 0), (0, 1)]
TILE_SIZE = 16

class Universal_list:
    def __init__(self, game):
        self.game = game
        self.list = {}

    def update(self, obj, pos):
        self.list[str(pos[0]) + ";" + str(pos[1])] = {'type': obj, 'pos': pos}


    def add(self, obj, pos):
        self.list[str(pos[0]) + ";" + str(pos[1])] = {'type': obj, 'pos': pos}


    def clear(self):
        # print(self.list)
        self.list = {}

    def rects_around(self, pos):
        tiles = []
        tile_pos = (int(pos[0] // TILE_SIZE), int(pos[1] // TILE_SIZE))

        for offset in NEIGHOUR_OFFSETS:
            check_loc = str(pos[0]) + ";" + str(pos[1])
            if check_loc in self.list:
                tiles.append(self.list[check_loc])
        return tiles
    
    def physics_rects_around(self, pos):
        rects = []
        for tile in self.tiles_around(pos):
            if tile['type'] == 'wall':
                rects.append(pygame.Rect(tile['pos'][0] * self.tile_size, tile['pos'][1] * self.tile_size, self.tile_size, self.tile_size))
        return rects


class PhysicsEntity:
    def __init__(self, game, pos, type, size=16, speed=1):
        self.game = game
        self.pos = list((int(pos[0] / size * size), int(pos[1] / size * size)))
        print(self.pos)
        self.e_type = type
        self.size = size
        self.speed = speed
        self.is_target = False
        self.flip_x = False
        self.flip_y = False
        self.timer = 0
        self.action = ''
        #self.set_action('side')

        self.game.list.add(self.e_type, self.pos)
        self.collisions = {'up': False, 'down': False, 'right': False, 'left': False}



    def rect(self):
        return pygame.Rect(self.pos[0], self.pos[1], self.size, self.size)
    
    def set_action(self, action):
        # for handling states
        if action != self.action:
            self.action = action
            self.image = self.game.assets[self.e_type + '/' + self.action]
    
    def update(self, is_moving, movement=(0,0)):
        self.game.list.update(self.e_type, self.pos)
        self.collisions = {'up': False, 'down': False, 'right': False, 'left': False}

        for obj in self.game.list.rects_around(self.pos):
            if obj['pos'] == NEIGHOUR_OFFSETS[0]:
                self.collisions['left'] = True           
    
    def render(self, surf):
        surf.blit(pygame.transform.flip(self.image, self.flip_x, False), self.pos)

class Player(PhysicsEntity):
    def __init__(self, game, pos, type, size=16):
        super().__init__(game, pos, 'baba', size)
        self.set_action('side')
    
    def update(self, is_moving, movement=(0, 0)):
        super().update(is_moving, movement)

        self.timer = max(0, self.timer - 1)
        # print(self.timer)

        # movement
        if self.timer == 0 and is_moving:
            if movement[0] == -1 and not self.collisions['left']:
                self.pos[0] += movement[0] * 16
            elif movement[0] == 1 and not self.collisions['right']:
                self.pos[0] += movement[0] * 16
            elif movement[1]:
                self.pos[1] += movement[1] * 16
            self.timer += 5

        # sprite flip_x logic
        if movement[0] < 0 and self.timer != 0:
            self.set_action('side')
            self.flip_x = True
        elif movement[0] > 0 and self.timer != 0:
            self.set_action('side')
            self.flip_x = False
            
        # up and down sprite
        if movement[1] < 0 and self.timer != 0:
            self.set_action('up')
        elif movement[1] > 0 and self.timer != 0:
            self.set_action('down')


class Wall(PhysicsEntity):
    def __init__(self, game, pos, type, size=16, speed=1):
        super().__init__(game, pos, 'wall', size, speed)
        self.set_action('idle')

    def update(self, is_moving, movement=(0, 0)):
        super().update(is_moving, movement)

class Flag(PhysicsEntity):
    def __init__(self, game, pos, type, size=16, speed=1):
        super().__init__(game, pos, 'flag', size, speed)
        self.set_action('idle')

    def update(self, is_moving, player_rect, movement=(0, 0)):
        super().update(is_moving, movement)

        rect = self.rect()
        if rect.colliderect(player_rect):
            print('win')
        
class RuleBlocks:
    def __init__(self):
        self.rules = {} # all rule block types in the game
        self.map_rules = [] # all rule blocks currently in the level (parsed from tilemap)
        self.rules_on = {} # if rule is properly activated, it updates this to tell the world

    def update(self):
        # detects if pushed (negates if future space is occupied)
        # determine if rule is valid
        pass

    def render(self):
        # draws all rule blocks into the main world
        pass

