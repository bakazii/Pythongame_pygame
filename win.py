import pygame
pygame.font.init()
label = pygame.font.Font('Fonts/Akt-VariableFont_wght.ttf',40)
def win(screen):
    win_label = label.render('Поздравляем ты победил!',True,(239,245,122))
    exit_label = label.render('Нажмите x чтобы выйти',True,(150,23,42))
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_x:
                    pygame.quit()
                    exit()
        screen.fill((149,245,122))

        screen.blit(win_label,(155,140))
        screen.blit(exit_label,(100,300))

        pygame.display.flip()