import pygame
import sys

pygame.init()
font = pygame.font.SysFont("Arial", 36)
WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Draw with Me")
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# palette
palette = [
    (255, 0, 0),    # Red
    (255, 165, 0),  # Orange
    (255, 255, 0),  # Yellow
    (0, 255, 0),    # Green
    (0, 0, 255),    # Blue
    (128, 0, 128),  # Purple
]

square_size = 50
padding = 10
text_offset = 50
selected_color = palette[0]

# canvas
canvas = pygame.Surface((WIDTH, HEIGHT))
canvas.fill(WHITE)

running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    mouse_pressed = pygame.mouse.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # palette mechanic
        if event.type == pygame.MOUSEBUTTONDOWN:
            for i, color in enumerate(palette):
                x = padding
                y = padding + text_offset + i * (square_size + padding)
                rect = pygame.Rect(x, y, square_size, square_size)
                if rect.collidepoint(mouse_pos):
                    selected_color = color
                    print(f"Selected color: {color}")

    if mouse_pressed[0]:
        if mouse_pos[0] > square_size + 2 * padding:
            pygame.draw.circle(canvas, selected_color, mouse_pos, 10)

    # draw canvas, palette
    screen.blit(canvas, (0, 0))
    for i, color in enumerate(palette):
        x = padding
        y = padding + text_offset + i * (square_size + padding)
        rect = pygame.Rect(x, y, square_size, square_size)
        pygame.draw.rect(screen, color, rect)
        if color == selected_color:
            pygame.draw.rect(screen, BLACK, rect, 3)

    # text
    text_surface = font.render("Colors", True, BLACK)
    screen.blit(text_surface, (padding, padding))  # top-left corner

    pygame.display.flip()

pygame.quit()
sys.exit()