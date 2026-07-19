class Objectmap:
    def __init__(self, game):
        '''tilemap but for entities'''
        self.game = game
        self.tilemap = {}
        
    def render(self, surf):
        surf.blit()