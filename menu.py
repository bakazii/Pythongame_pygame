import pygame
label = pygame.font.SysFont('Fonts/Roboto-Bold.ttf',40,False,True)
another_label = pygame.font.SysFont('Fonts/Roboto-Bold.ttf',80,True)
hi_label = label.render('Привет! это игра The Last Ram',True,(48,173,42))
start_label = another_label.render('Играть',True,(15,199,2))
label_rect = start_label.get_rect(topleft=(250,450))
running = True
def menu(screen):
    global running
    while running:
        screen.fill('Blue')
        screen.blit(hi_label,(155,50))
        screen.blit(start_label,label_rect)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if label_rect.collidepoint(event.pos):
                        running = False
                        break