import pygame
class Bullet(pygame.sprite.Sprite):
    def __init__(self,screen,player):
        super(Bullet,self).__init__()
        self.screen = screen
        self.rect = pygame.Rect(0,0,10,15)
        self.color = 150,91,32
        self.speed = 30
        self.rect.centerx = player.rect.centerx
        self.rect.top = player.rect.top
        self.y = float(self.rect.y)
    def update(self):
        self.y -= self.speed
        if self.speed > 5:
            self.speed -= 1
        self.rect.y = self.y
    def draw_bullet(self):
        pygame.draw.rect(self.screen,self.color,self.rect)

