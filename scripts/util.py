import pygame
import os

BASE_IMG_PATH = 'images/entities/'

def draw_text(text):
    font = pygame.font.Font(None, 36)
    text_surf = font.render(text, True, (255, 255, 255))
    return text_surf

def load_image(path):
    img = pygame.image.load(BASE_IMG_PATH + path).convert()
    img.set_colorkey((0,0,0))
    return img

def load_images(path):
    images = []
    for image_name in sorted(os.listdir(BASE_IMG_PATH + path)):
        images.append(load_image(path + '/' + image_name))
    return images

class Animation:
    def __init__(self, images, img_dur=5, loop=True):
        self.images = images
        self.img_dur = img_dur
        self.loop = loop
        self.done = False
        self.frame = 0

    def copy(self):
        return Animation(self.images, self.img_dur, self.bool)
    
    def update(self):
        if self.loop:
            self.frame = (self.frame + 1) % (self.img_dur * len(self.images))
        else:
            self.frame = min(self.frame + 1, self.img_dur * len(self.images))
            if self.frame >= (self.img_dur * len(self.images)):
                self.done = True

    def img(self):
        return self.images[int(self.frame / self.img_dur)]
