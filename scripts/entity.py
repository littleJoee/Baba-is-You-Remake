import pygame

class PhysicsEntity:
    def __init__(self, game, pos, type, size=16, speed=1):
        self.game = game
        self.pos = list(pos)
        self.e_type = type
        self.size = size
        self.speed = speed
        self.is_target = False
        self.flip_x = False
        self.flip_y = False
        self.timer = 0
        self.action = ''
        #self.set_action('side')


    def rect(self):
        return pygame.Rect(self.pos[0], self.pos[1], self.size, self.size)
    
    def set_action(self, action):
        # for handling states
        if action != self.action:
            self.action = action
            self.image = self.game.assets[self.e_type + '/' + self.action]
    
    def update(self, is_moving, movement=(0,0)):
        # print(self.pos, is_moving, movement)
        pass

    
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
            if movement[0]:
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

class Flag(PhysicsEntity):
    def __init__(self, game, pos, type, size=16, speed=1):
        super().__init__(game, pos, 'flag', size, speed)
        self.set_action('idle')

    def update(self, is_moving, player_rect, movement=(0, 0)):
        super().update(is_moving, movement)
        rect = self.rect()
        if rect.colliderect(player_rect):
            print('win')
        
