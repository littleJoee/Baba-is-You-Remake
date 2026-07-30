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
    def __init__(self, game, pos, type, img='idle', size=16, speed=1):
        self.game = game
        self.pos = list((int(pos[0] / size * size), int(pos[1] / size * size)))
        self.e_type = type
        self.size = size
        self.speed = speed
        self.is_target = False
        self.flip_x = False
        self.timer = 0

        self.obj_type = ''
        self.action = ''
        self.set_action(img)

    def try_move(self, dx, dy, dict_map):
        """Attempt to move this entity by (dx, dy) in tile units.

        Returns True when the move completes (possibly after pushing other entities),
        or False if blocked.
        """
        if self.has_property('stop'):
            return False

        move_px_x = dx * TILE_SIZE
        move_px_y = dy * TILE_SIZE

        # Horizontal movement
        if move_px_x != 0:
            self.pos[0] += move_px_x
            key = f'{self.pos[0]};{self.pos[1]}'

            if key not in dict_map:
                return True  # nothing blocking here

            # There's something in the destination tile (tilemap or entity). Check entities.
            for entity in self.game.entities:
                if entity is self:
                    continue
                if self.rect().colliderect(entity.rect()):
                    if entity.has_property('push'):
                        is_moved = entity.try_move(dx, dy, dict_map)
                        if not is_moved:
                            # undo horizontal move using TILE_SIZE-scaled value
                            self.pos[0] -= move_px_x
                            return False
                        return True
                    else:
                        # blocked by non-pushable entity
                        self.pos[0] -= move_px_x
                        return False

            # If the map indicates a blockage but no entity handled it, undo and fail
            self.pos[0] -= move_px_x
            return False

        # Vertical movement
        if move_px_y != 0:
            self.pos[1] += move_px_y
            key = f'{self.pos[0]};{self.pos[1]}'

            if key not in dict_map:
                return True

            for entity in self.game.entities:
                if entity is self:
                    continue
                if self.rect().colliderect(entity.rect()):
                    if entity.has_property('push'):
                        is_moved = entity.try_move(dx, dy, dict_map)
                        if not is_moved:
                            # undo vertical move
                            self.pos[1] -= move_px_y
                            return False
                        self.update_anim(dx, dy)
                        return True
                    else:
                        # blocked by non-pushable entity
                        self.pos[1] -= move_px_y
                        return False

            # If the map indicates a blockage but no entity handled it, undo and fail
            self.pos[1] -= move_px_y
            return False

        # No movement requested (dx==0 and dy==0)
        return True

    def rect(self):
        return pygame.Rect(self.pos[0], self.pos[1], self.size, self.size)
    
    def set_action(self, action):
        # for handling states
        if action != self.action:
            self.action = action
            self.image = self.game.assets[self.e_type + '/' + self.action]
    
    def update_anim(self, dx, dy):
        print('updating')
        if self.e_type == 'baba':
            # sprite flip_x logic
            if dx < 0 and self.timer != 0:
                self.set_action('side')
                self.flip_x = True
            elif dy > 0 and self.timer != 0:
                self.set_action('side')
                self.flip_x = False
                
            # up and down sprite
            if dy < 0 and self.timer != 0:
                self.set_action('up')
            elif dy > 0 and self.timer != 0:
                self.set_action('down')   
        else: self.set_action('idle')

    def has_property(self, prop):
        if prop not in self.game.rules:
            return False
        if self.e_type in self.game.rules[prop]:
            return True
        return False

    
    def render(self, surf):
        surf.blit(pygame.transform.flip(self.image, self.flip_x, False), self.pos)
        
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
