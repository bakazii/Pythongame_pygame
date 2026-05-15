import pygame
import random

class Enemy(pygame.sprite.Sprite):

    def __init__(self,screen):
        super(Enemy,self).__init__()
        self.screen = screen
        self.image = pygame.image.load('Images/New Piskel-1.png (6).png')
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0,700 - self.rect.width)
        self.rect.y = -self.rect.height
        self.speed = 3
        self.hp = 3

    def update(self):
        self.rect.y += self.speed

class Fast_enemy(Enemy):
    def __init__(self,screen):
        super().__init__(screen)
        self.image = pygame.image.load('Images/New Piskel-2.png (1).png')
        self.speed = 7
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0,700-self.rect.width)
        self.hp = 2
        self.speed_x = random.choice([-4,4])
    def update(self):
        self.rect.y += self.speed
        self.rect.x += self.speed_x
        if self.rect.right >= 700:
            self.rect.right = 700
            self.speed_x = -self.speed_x
        elif self.rect.left <= 0:
            self.rect.left = 0
            self.speed_x = -self.speed_x

class Glitch(Enemy):
    def __init__(self,screen):
        super().__init__(screen)
        self.image = pygame.image.load('Images/New Piskel-1.png (9).png')
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0,300 - self.rect.width)
        self.hp = 1
        self.speed = 13
        self.teleport = 5
        self.speed_x = random.choice([-8,8])

    def update(self):
        self.rect.y += self.speed
        self.rect.x += self.speed_x
        if self.rect.right >= 700:
            self.rect.right = 700
            self.speed_x = -self.speed_x
        elif self.rect.left <= 0:
            self.rect.left = 0
            self.speed_x = -self.speed_x
        elif random.random() < 0.05:
            self.speed_x = -self.speed_x
        elif random.random() < 0.06:
            for i in range(self.teleport):
                self.rect.x += self.speed_x
class Boss(Enemy):
    def __init__(self,screen):
        super().__init__(screen)
        self.image = pygame.image.load('Images/New Piskel-3.png (1).png')
        self.rect = self.image.get_rect()
        self.rect.centerx = 350
        self.rect.y = -200
        self.speed = 1
        self.hp = 50

    def update(self):
        self.rect.y += self.speed
        self.speed += 0.001
