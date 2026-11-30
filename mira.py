import pygame

class Player:
    """Classe para gerir o porco espim"""

    def __init__(self,rb_game):
        """Inicializar o porco espim e posiçao pa começar"""
        self.screen = rb_game.screen
        self.settings = rb_game.settings
        self.screen_rect = rb_game.screen.get_rect()

        #Controlo de movimento da mira
        self.movendo_direita = False
        self.movendo_esquerda = False
        self.movendo_cima = False
        self.movendo_baixo = False


        #carregar a imagem do porco espim
        self.image = pygame.image.load('images/mira.png')
        self.image = pygame.transform.scale(self.image, (self.settings.mira_largura, self.settings.mira_altura))
        self.rect = self.image.get_rect()

        #definir posiçao inicial da mira

        self.rect.midbottom = self.screen_rect.midbottom

        #Guarda a posição X e Y da mira

        self.x = float (self.rect.x)
        self.y = float (self.rect.y)


    def update(self):
        #atualiza a posição da mira
        if self.movendo_direita and self.rect.right < self.screen_rect.right:
            self.x += self.settings.mira_speed
        if self.movendo_esquerda and self.rect.left > 0:
            self.x -= self.settings.mira_speed

        if self.movendo_cima and self.rect.top > 0:
            self.y -= self.settings.mira_speed
        if self.movendo_baixo and self.rect.bottom < self.screen_rect.bottom:
            self.y += self.settings.mira_speed

        self.rect.x = self.x
        self.rect.y = self.y

    def blitme(self):
        #desenha a nave na posiçao atual
        self.screen.blit(self.image, self.rect)
