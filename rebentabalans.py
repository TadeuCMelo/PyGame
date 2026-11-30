import sys
import pygame
from settings import Settings
from mira import Player
from balans import Balan
from porco_espim import Projetil
from pygame.sprite import Group

class RebentaBalans:
    """Classe principal do jogo para gerir os comportamentos e recursos do jogo"""

    def __init__(self):
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height)) 

        self.porcoespim = Player(self)

        self.balans = Group()
        self.projeteis = Group()

        for i in range(15):
            balan = Balan(self)
            self.balans.add(balan)


        self.projeteis = pygame.sprite.Group()

        self.bg_color = self.settings.bg_color
        pygame.display.set_caption(self.settings.screen_caption)


    def run_game(self):
        while True:
            self._update_screen()
            self.porcoespim.update()
            self._check_events()
            self.balans.update()
            self.projeteis.update()


    def _check_events(self):
        """ Verificar eventos de teclado e rato """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _check_keydown_events(self, event):
        """responder aos eventos de keydown"""
        if event.key == pygame.K_RIGHT:
            #vai mexer pa direita
            self.porcoespim.movendo_direita = True
        elif event.key == pygame.K_LEFT:
            #vai mexer pa esquerda
            self.porcoespim.movendo_esquerda = True
        elif event.key == pygame.K_UP:
            #vai mexer pa esquerda
            self.porcoespim.movendo_cima = True
        elif event.key == pygame.K_DOWN:
            #vai mexer pa esquerda
            self.porcoespim.movendo_baixo = True
        elif event.key == pygame.K_SPACE:
            self._disparar()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.porcoespim.movendo_direita = False
        elif event.key == pygame.K_LEFT:
            self.porcoespim.movendo_esquerda = False
        elif event.key == pygame.K_UP:
            #vai mexer pa cima
            self.porcoespim.movendo_cima = False
        elif event.key == pygame.K_DOWN:
            #vai mexer pa baixo
            self.porcoespim.movendo_baixo = False

    def _disparar(self):
        """Dispara na posição da mira e vê se acertou num balão"""
        pos = self.porcoespim.rect.center

        for balan in self.balans:
            if balan.rect.collidepoint(pos):
                x = pos[0] - balan.rect.x
                y = pos[1] - balan.rect.y
                if balan.mask.get_at((x, y)):
                    balan.kill()   # rebenta o balão e não deixa nada
                    return

        # só chega aqui se falhou
        self.projeteis.add(Projetil(self))

    
    
    def _update_screen(self):
        # Redesenha o ecrã a cada passagem pelo loop
        self.screen.fill(self.bg_color)
        self.balans.draw(self.screen)
        self.porcoespim.blitme()
        self.projeteis.draw(self.screen)


        pygame.display.flip()


if __name__ == '__main__':
    # Cirar o nosso objeto do jogo e iniciar o loop principal
    rb = RebentaBalans()
    rb.run_game()
