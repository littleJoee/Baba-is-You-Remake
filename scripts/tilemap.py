class Tilemap:
    def __init__(self, game):
        self.game = game
        self.tilemap = {}
        
    def render(self, surf):
        surf.blit()