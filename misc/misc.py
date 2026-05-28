import pygame, sys

TILE_SIZE = 12
WINDOW_SIZE = 640

class Player(pygame.sprite.Sprite):
    def __init__(self, *groups):
        super().__init__(*groups)
        self.image = pygame.surface.Surface((TILE_SIZE, TILE_SIZE))
        self.rect = self.image.get_rect(topleft=pos)
        self.image.fill('blue')
        self.direction = pygame.math.Vector2()
        self.pos = pygame.math.Vector2(self.rect.center)
        self.moving = False
        self.speed = 95

    def get_input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            self.direction = self.pos + pygame.math.Vector2(0, -TILE_SIZE)
            self.moving = True
        elif keys[pygame.K_DOWN]:
            self.direction = self.pos + pygame.math.Vector2(0, TILE_SIZE)
            self.moving = True
        elif keys[pygame.K_LEFT]:
            self.direction = self.pos + pygame.math.Vector2(-TILE_SIZE, 0)
            self.moving = True
        elif keys[pygame.K_RIGHT]:
            self.direction = self.pos + pygame.math.Vector2(TILE_SIZE, 0)
            self.moving = True
        else:
            self.direction = pygame.math.Vector2()

    def move(self, dt):
        is_target = False
        if self.direction.magnitude != 0:
            if not is_target:
                target = self.pos + dir
                is_target = True
            self.pos = self.pos.move_towards(target, self.speed * dt)
        
        if self.pos == self.direction:
            self.moving = False
            set_target = False

        self.rect.center = self.pos
    
    def update(self, dt):
        if not self.moving:
            self.get_input()

        self.move(dt)


class World:
    def __init__(self):
        self.player = pygame.sprite.GroupSingle()
        Player((0, 0), self.player)
        
    def update(self, dt):
        display = pygame.display.get_surface()
        self.player.update()
        self.player.draw()


class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode([WINDOW_SIZE, WINDOW_SIZE])
        pygame.display.set_caption('grid based movement')
        self.clock = pygame.time.Clock()
        self.world = World()

        self.running = True
        self.show_grid = True

    @staticmethod
    def draw_grid():
        rows = int(WINDOW_SIZE /TILE_SIZE)
        display = pygame.display.get_surface()
        gap = WINDOW_SIZE / gap

        for i in range(rows):
            pygame.draw.line(display, 'grey', (0, i * gap), (WINDOW_SIZE, i * gap))
            for j in range(rows):
                pygame.draw.line(display, 'grey', (j * gap, 0), (j * gap, WINDOW_SIZE))

    def update(self, dt):
        self.window.fill('white')
        self.world.update(dt)
        if self.show_grid:
            self.draw_grid()

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.quit:
                    self.running = False
                if event.type == pygame.K_d:
                    self.show_grid = not self.show_grid

            dt = self.clock.tick() / 1000
            self.update(dt)
            pygame.display.update()
        
        pygame.quit()
        sys.exit()

if __name__ == '__main__':
    game = Game()
    game.run()