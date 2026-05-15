import pygame
import Controls
from pygame.sprite import Group
from player import Player
from Controls import stats
from menu import menu
from lose import lose
pygame.font.init()
label = pygame.font.SysFont('Fonts/Roboto-Bold.ttf',40,False,True)
screen = pygame.display.set_mode((700,1000))
def Game():
    health = 3
    clock = pygame.time.Clock()
    pygame.init()
    pygame.display.set_caption('Оперативке страшно!')
    screen_color = (0,0,0)
    player = Player(screen)
    enemies = Group()
    bullets = Group()
    stats['kills'] = 0
    stats['boss_spawned'] = False
    while True:
        kills_label = label.render(f'Количество убийств: {stats['kills']}',True,(252,165,3))
        hp_label = label.render(f"Количество здоровья {health}",True,(17,143,0))
        Controls.events(screen,player,bullets,enemies)
        player.update()
        enemies.update()
        if Controls.check_damage(enemies):
            health -= 1
            if health <= 0:
                return 'lose'
        Controls.update_bullets(enemies,bullets,screen)
        Controls.update(screen_color,screen,player,enemies,bullets,kills_label,hp_label)
        clock.tick(60)
menu(screen)
while True:
    state = Game()
    if state == 'lose':
        lose(screen)