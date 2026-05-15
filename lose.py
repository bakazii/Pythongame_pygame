import pygame
label = pygame.font.SysFont('Fonts/Roboto-Bold.ttf',40,False,True)
another_label = pygame.font.SysFont('Fonts/Roboto-Bold.ttf',80,True)
restart_label = another_label.render('Заново',True,(36,105,17))
label_lose_rect = restart_label.get_rect(topleft=(250,400))
lose_label = label.render('Вы проиграли!',True,(12,31,66))
def lose(screen):
    running = True
    while running:
        screen.fill((115,23,23))
        screen.blit(lose_label,(250,200))
        screen.blit(restart_label,label_lose_rect)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if label_lose_rect.collidepoint(event.pos):
                        return