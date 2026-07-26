class Objectmap:
    def __init__(self, game):
        '''tilemap but for entities'''
        self.game = game
        self.obj_map = {}

    def render(self, surf):
        for obj in self.obj_map:
            surf.blit(self.game.asset[obj['obj'] + '/idle'], obj['pos'])