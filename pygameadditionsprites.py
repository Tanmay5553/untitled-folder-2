import os
import random

import pygame


pygame.init()
ASSET_DIR = os.path.dirname(os.path.abspath(__file__))

background = pygame.image.load(os.path.join(ASSET_DIR, "GameBg.png"))
screen = pygame.display.set_mode(background.get_size())
pygame.display.set_caption("Player and Enemies")
clock = pygame.time.Clock()


class Player(pygame.sprite.Sprite):
	def __init__(self):
		super().__init__()
		self.image = pygame.image.load(
			os.path.join(ASSET_DIR, "Player.png")
		).convert_alpha()
		self.rect = self.image.get_rect(center=screen.get_rect().center)
		self.speed = 5

	def update(self):
		keys = pygame.key.get_pressed()
		dx = int(keys[pygame.K_RIGHT] or keys[pygame.K_d]) - int(
			keys[pygame.K_LEFT] or keys[pygame.K_a]
		)
		dy = int(keys[pygame.K_DOWN] or keys[pygame.K_s]) - int(
			keys[pygame.K_UP] or keys[pygame.K_w]
		)
		self.rect.move_ip(dx * self.speed, dy * self.speed)
		self.rect.clamp_ip(screen.get_rect())


class Enemy(pygame.sprite.Sprite):
	def __init__(self):
		super().__init__()
		self.image = pygame.image.load(
			os.path.join(ASSET_DIR, "Enemy.png")
		).convert_alpha()
		self.rect = self.image.get_rect()
		self.place_randomly()

	def place_randomly(self):
		self.rect.x = random.randint(0, max(0, screen.get_width() - self.rect.width))
		self.rect.y = random.randint(0, max(0, screen.get_height() - self.rect.height))


player = Player()
enemies = pygame.sprite.Group()
for _ in range(7):
	enemies.add(Enemy())
all_sprites = pygame.sprite.Group(player, *enemies.sprites())

score = 0
font = pygame.font.Font(None, 36)
running = True

while running:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False

	player.update()

	for enemy in pygame.sprite.spritecollide(player, enemies, False):
		score += 1
		# Avoid scoring repeatedly if the enemy's new position overlaps the player.
		for _ in range(100):
			enemy.place_randomly()
			if not enemy.rect.colliderect(player.rect):
				break

	screen.blit(background, (0, 0))
	all_sprites.draw(screen)
	score_image = font.render(f"Score: {score}", True, (255, 255, 255))
	screen.blit(score_image, (10, 10))
	pygame.display.flip()
	clock.tick(60)

pygame.quit()
