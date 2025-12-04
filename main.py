import pygame
import sys
import time
from config import *
from utils import draw_grid, render_generation, count_neighbors

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Conway’s Game of Life")

grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
running = False
generation = 0

def step():
    global grid, generation
    new_grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    for r in range(ROWS):
        for c in range(COLS):
            neighbors = count_neighbors(grid, r, c)
            if grid[r][c] == 1:
                if neighbors in (2, 3):
                    new_grid[r][c] = 1
            else:
                if neighbors == 3:
                    new_grid[r][c] = 1
    grid[:] = new_grid
    generation += 1

def main():
    global running, grid, generation
    clock = pygame.time.Clock()
    while True:
        screen.fill(BG)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running = not running
                if event.key == pygame.K_c:
                    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
                    generation = 0
                if event.key == pygame.K_s:
                    step()
            if pygame.mouse.get_pressed()[0]:
                mx, my = pygame.mouse.get_pos()
                grid[my // CELL][mx // CELL] = 1
            if pygame.mouse.get_pressed()[2]:
                mx, my = pygame.mouse.get_pos()
                grid[my // CELL][mx // CELL] = 0
        if running:
            step()
            time.sleep(0.1)
        draw_grid(screen, grid)
        render_generation(screen, generation)
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
