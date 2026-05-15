import random
from win import win
import pygame
from bullets import Bullet
from Enemys import Enemy, Fast_enemy, Glitch,Boss
pygame.mixer.init()
shot_sound = pygame.mixer.Sound('Sounds/pistol-short-single-shot.mp3')
pygame.init()
spawn_rate = 2000
spawn_enemy = pygame.USEREVENT + 1
pygame.time.set_timer(spawn_enemy,spawn_rate)
stats = {'kills': 0,'boss_spawned': False}
pygame.mixer.init()
bg_sound = pygame.mixer.Sound('Sounds/82211c9a72c3705.mp3')
glitch_sound = pygame.mixer.Sound('Sounds/2fb4ddef47d606d.mp3')
boss_battle_sound = pygame.mixer.Sound('Sounds/Epichnaya_muzyka_dlya_bitvy_s_bossom_-_3_greenfish_(SkySound.cc).mp3')
bg_sound.play()

def check_damage(enemies):
    for enemy in enemies:
        if enemy.rect.top > 1000:
            enemy.kill()
            return True
    return False

def events(sscreen,Player,bullets,enemies):
    global spawn_rate
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                Player.mright = True
            elif event.key == pygame.K_a:
                Player.mleft = True
            elif event.key == pygame.K_SPACE:
                shot_sound.play()
                new_bullet = Bullet(sscreen,Player)
                bullets.add(new_bullet)
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_d:
                Player.mright = False
            elif event.key == pygame.K_a:
                Player.mleft = False
        elif event.type == spawn_enemy:
            if stats['kills'] % 5 == 0 and spawn_rate > 600:
                spawn_rate -= 200
                pygame.time.set_timer(spawn_enemy, spawn_rate)
            if stats['kills'] >= 50 and not stats['boss_spawned']:
                boss_battle_sound.play()
                bg_sound.stop()
                new_boss = Boss(sscreen)
                enemies.add(new_boss)
                stats['boss_spawned'] = True
            elif not stats['boss_spawned']:
                a = random.random()
                if a < 0.3:
                    enemies.add(Fast_enemy(sscreen))
                elif a < 0.5:
                    glitch_sound.play()
                    enemies.add(Glitch(sscreen))
                else:
                    enemies.add(Enemy(sscreen))
def update(screen_color,sscreen,player,enemies,bullets,hp_label,kills_label):
    sscreen.fill(screen_color)
    for bullet in bullets.sprites():
        bullet.draw_bullet()
    player.output()

    enemies.draw(sscreen)

    sscreen.blit(hp_label,(10,880))
    sscreen.blit(kills_label,(10,10))

    pygame.display.flip()

def update_bullets(enemies,bullets,screen):
    bullets.update()
    for bullet in bullets.copy():
        if bullet.rect.bottom <= -100:
            bullets.remove(bullet)

        collisions = pygame.sprite.groupcollide(bullets,enemies,True,False)
        for hit_enemies in collisions.values():
            for enemy in hit_enemies:
                enemy.hp -= 1
                if enemy.hp <= 0:
                    if isinstance(enemy,Boss):
                        boss_battle_sound.stop()
                        win(screen)
                    enemy.kill()
                    stats['kills'] += 1
        pygame.sprite.groupcollide(bullets,enemies,True,True)