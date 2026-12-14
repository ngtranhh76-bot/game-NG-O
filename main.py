import pygame
pygame.init()
screen = pygame.display.set_mode((600,500))
game.display.set_caption("GAME DIEU KHIEN NGAO")

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
       running = False
pygame.quit()      
