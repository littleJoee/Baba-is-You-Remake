import pygame

class PhysicsEntity:
    def __init__(self, game, pos, type, size=16, speed=1):
        self.game = game
        self.pos = list(pos)
        self.e_type = type
        self.size = size
        self.speed = speed
        self.is_target = False
        self.timer = 0


    def rect(self):
        return pygame.rect(self.pos[0], self.pos[1], self.size, self.size)
    
    def update(self, is_moving, movement=(0,0)):
        # print(self.pos, is_moving, movement)
        pass

    
    def render(self, surf):
        surf.blit(self.game.assets[self.e_type], self.pos)

class Player(PhysicsEntity):
    def __init__(self, game, pos, type, size=16):
        super().__init__(game, pos, 'player', size)
    
    def update(self, is_moving, movement=(0, 0)):
        super().update(is_moving, movement)

        self.timer = max(0, self.timer - 1)
        print(self.timer, is_moving)

        if self.timer == 0 and is_moving:
            if movement[0]:
                self.pos[0] += movement[0] * 16
            elif movement[1]:
                self.pos[1] += movement[1] * 16
            self.timer += 10