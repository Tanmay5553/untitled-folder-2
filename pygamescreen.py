import sys
from pathlib import Path

import pygame


pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PLAYER_SIZE = 64
PLAYER_SPEED = 5

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My Game")
clock = pygame.time.Clock()
player_path = Path(__file__).resolve().parent / "Player.png"
try:
	player_image = pygame.image.load(str(player_path)).convert_alpha()
	player_image = pygame.transform.smoothscale(player_image, (PLAYER_SIZE, PLAYER_SIZE))
except (pygame.error, FileNotFoundError):
	player_image = None

player_rect = pygame.Rect(
	(SCREEN_WIDTH - PLAYER_SIZE) // 2,
	(SCREEN_HEIGHT - PLAYER_SIZE) // 2,
	PLAYER_SIZE,
	PLAYER_SIZE,
)
font = pygame.font.Font(None, 28)

running = True
while running:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False

	keys = pygame.key.get_pressed()
	player_rect.x += (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * PLAYER_SPEED
	player_rect.y += (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * PLAYER_SPEED
	player_rect.clamp_ip(screen.get_rect())

	
	screen.fill((24, 35, 54))
	pygame.draw.rect(screen, (37, 57, 78), (0, 440, SCREEN_WIDTH, 160))
	pygame.draw.line(screen, (77, 111, 121), (0, 440), (SCREEN_WIDTH, 440), 3)

	if player_image:
		screen.blit(player_image, player_rect)
	else:
		pygame.draw.rect(screen, (80, 200, 140), player_rect, border_radius=10)

	instructions = font.render("Move with the arrow keys", True, (235, 240, 245))
	screen.blit(instructions, (20, 20))

	pygame.display.flip()
	clock.tick(60)

pygame.quit()
sys.exit()
