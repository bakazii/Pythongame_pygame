import pygame
pygame.init()
class Player:
    def __init__(self,screen):
        self.screen = screen
        self.image = pygame.image.load('Images/New Piskel-1.png (8).png')
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom
        self.speed = 9
        self.mleft = False
        self.mright = False
    def output(self):
        self.screen.blit(self.image,self.rect)
    def update(self):
        if self.mright and self.rect.right < self.screen_rect.right:
            self.rect.centerx += self.speed
        elif self.mleft and self.rect.left > 0:
            self.rect.centerx -= self.speed