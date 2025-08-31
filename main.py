import pygame
import random


SCREEN_WIDTH, SCREEN_HEIGHT = 900, 900
MOVEMENT_SPEED = 6
FONT_SIZE = 72


pygame.init()


background_image = pygame.transform.scale(pygame.image.load("download.jpg"),
                                          (SCREEN_WIDTH, SCREEN_HEIGHT))


font = pygame.font.SysFont("Times New Roman", FONT_SIZE)


class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)  # Fill sprite with color
        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):
        self.rect.x = max(min(self.rect.x + x_change, SCREEN_WIDTH - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + y_change, SCREEN_HEIGHT - self.rect.height), 0)



screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Red & White Collision")
all_sprites = pygame.sprite.Group()

# Create white square (player)
white_square = Sprite(pygame.Color('pink'), 30, 30)
white_square.rect.x, white_square.rect.y = 50, 50
all_sprites.add(white_square)

# Create red square (enemy)
red_square = Sprite(pygame.Color('blue'), 30, 30)
red_square.rect.x, red_square.rect.y = 200, 200
all_sprites.add(red_square)

# Game loop control variables
running, won = True, False
clock = pygame.time.Clock()

# Main game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_x):
            running = False

    if not won:
        # Player control (white square)
        keys = pygame.key.get_pressed()
        x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * MOVEMENT_SPEED
        y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * MOVEMENT_SPEED
        white_square.move(x_change, y_change)

        # Red square random movement
        red_square.move(random.choice([-3, -2, -1, 0, 1, 2, 3]),
                        random.choice([-3, -2, -1, 0, 1, 2, 3]))

        # Collision check
        if white_square.rect.colliderect(red_square.rect):
            all_sprites.remove(red_square)
            won = True

    # Drawing
    screen.blit(background_image, (0, 0))
    all_sprites.draw(screen)

    # Win message
    if won:
        win_text = font.render("You win!", True, pygame.Color('green'))
        screen.blit(win_text, ((SCREEN_WIDTH - win_text.get_width()) // 2,
                               (SCREEN_HEIGHT - win_text.get_height()) // 2))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
