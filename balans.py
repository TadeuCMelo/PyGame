import pygame
import random
from pygame.sprite import Sprite

class Balan(Sprite):
    """ Classe para gerir os balões """

    def __init__(self, rb_game):
        super().__init__()

        self.screen = rb_game.screen
        self.settings = rb_game.settings

        # Carregar imagem com transparência
        self.imagem_original = pygame.image.load(
            'images/balan.png'
        ).convert_alpha()

        # Redimensionar imagem
        self.image = pygame.transform.scale(
            self.imagem_original, (80, 100)
        )

        # Converter para escala de cinzentos
        imagem_cinzenta = pygame.transform.grayscale(self.image)

        # Escolher uma cor aleatória
        cores = [
            (255, 0, 0),
            (0, 100, 255),
            (0, 255, 0),
            (255, 220, 0),
            (255, 0, 200),
            (150, 0, 255),
            (0,0,0)
        ]

        cor = cores[random.randint(0, len(cores) - 1)]

        # Aplicar a cor
        camada = pygame.Surface(
            imagem_cinzenta.get_size(), pygame.SRCALPHA
        )
        camada.fill((*cor, 255))

        imagem_cinzenta.blit(
            camada,
            (0, 0),
            special_flags=pygame.BLEND_RGBA_MULT
        )

        self.image = imagem_cinzenta

        # Definir posição inicial
        screen_rect = self.screen.get_rect()

        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)

        self.rect.x = random.randint(
            0, screen_rect.width - self.rect.width
        )

        self.rect.bottom = screen_rect.bottom

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.direcao = random.choice([-1,1])

        # Escolher altura final aleatória
        self.destino_y = random.randint(
            0, screen_rect.height - self.rect.height
        )

    def update(self):
        """Fazer o balão subir até à posição final."""

        if self.rect.y > self.destino_y:

            self.y -= self.settings.balan_speed

            if self.y < self.destino_y:
                self.y = self.destino_y

            self.rect.y = self.y

        # Mexer para os lados
        self.x += self.settings.balan_speed_x * self.direcao
        screen_rect = self.screen.get_rect()

        if self.x <= 0:
            self.x = 0
            self.direcao = 0.5
        elif self.x >= screen_rect.width - self.rect.width:
            self.x = screen_rect.width - self.rect.width
            self.direcao = -0.5

        self.rect.x = self.x