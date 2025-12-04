import pygame
from config import *

def draw_grid(screen, grid):
    for r in range(ROWS):
        for c in range(COLS):
            rect = pygame.Rect(c * CELL, r * CELL, CELL, CELL)
            if grid[r][c] == 1:
                pygame.draw.rect(screen, LIVE, rect)
            pygame.draw.rect(screen, GRID, rect, 1)

def render_generation(screen, generation):
    font = pygame.font.SysFont("Arial", FONT_SIZE)
    text = font.render(f"Generation: {generation}", True, (255,255,255))
    screen.blit(text, (10, HEIGHT - 40))

def count_neighbors(grid, r, c):
    count = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr = r + dr
            nc = c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS:
                if grid[nr][nc] == 1:
                    count += 1
    return count
