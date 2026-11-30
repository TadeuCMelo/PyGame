import pygame
from pygame.sprite import Sprite

class Projetil(Sprite):
    """Porco-espinho esmagado que fica onde falhaste."""

    def __init__(self, rb_game):
        super().__init__()

        self.screen = rb_game.screen
        self.settings = rb_game.settings

        self.image = pygame.image.load('images/porcoespim_errou.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (68, 40))

        self.rect = self.image.get_rect()
        self.rect.center = rb_game.porcoespim.rect.center

    def update(self):
        pass
