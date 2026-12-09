import pygame
import random as rd
from math import ceil

# Customizable
grid_size = 30
width = 300
height = 300

pygame.init()
# screen
width = ceil(width / grid_size) * grid_size
height = ceil(height / grid_size) * grid_size
screen = pygame.display.set_mode((width, height))

clock = pygame.time.Clock()
running = True

# Snake stuff
snake_head = pygame.Rect((width // grid_size // 2)*grid_size, (height // grid_size // 2)*grid_size, grid_size, grid_size)
grid_x_amount = width//grid_size
grid_y_amount = height//grid_size
snake = [snake_head]

def collision_detect():
    if len(snake) > 2:
        for i in range(1, len(snake)):
            if snake[0].colliderect(snake[i]):
                return True
    return False

# Fruit stuff


def fruit_validity_checker():

    if len(snake) < (grid_x_amount*grid_y_amount):
        new_fruit_x = (rd.randint(0, grid_x_amount-1) * grid_size)
        new_fruit_y = (rd.randint(0, grid_y_amount-1) * grid_size)
        while pygame.Rect(new_fruit_x, new_fruit_y, grid_size, grid_size) in snake:
            new_fruit_x = (rd.randint(0, grid_x_amount-1) * grid_size)
            new_fruit_y = (rd.randint(0, grid_y_amount-1) * grid_size)
        return new_fruit_x, new_fruit_y
    return None, None


fruit_x, fruit_y = fruit_validity_checker()
fruit = pygame.Rect(fruit_x, fruit_y, grid_size, grid_size)

x = 0
y = 0
speed = grid_size
time_passed = 0
game_over = False
game_won = False

while running:
    dt = clock.tick(60) / 1000
    time_passed += dt

    screen.fill((0, 0, 0))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                snake = [(pygame.Rect((width // grid_size // 2)*grid_size, (height // grid_size // 2)*grid_size, grid_size, grid_size))]
                x = 0
                y = 0
                time_passed = 0
                game_over = False
                game_won = False
                new_fruit_x, new_fruit_y = fruit_validity_checker()
                fruit.x = new_fruit_x
                fruit.y = new_fruit_y
            
            if event.key == pygame.K_LEFT and x != speed:
                x = -speed
                y = 0
            elif event.key == pygame.K_RIGHT and x != -speed:
                x = speed
                y = 0
            elif event.key == pygame.K_UP and y != speed:
                x = 0
                y = -speed
            elif event.key == pygame.K_DOWN and y != -speed:
                x = 0
                y = speed
    pygame.draw.rect(screen, "white", fruit)

    if game_over:
        for snake_part in snake:
            pygame.draw.rect(screen, "red", snake_part)
    if game_won:
        for snake_part in snake:
            pygame.draw.rect(screen, "gold", snake_part)

    if time_passed > 0.150 and not (game_over or game_won):
        time_passed = 0
        new_x = snake[0].x + x
        new_y = snake[0].y + y

        if 0 <= new_x < width and 0 <= new_y < height:

            snake.insert(0, pygame.Rect(new_x, new_y, grid_size, grid_size))
 

            if new_x == fruit.x and new_y == fruit.y:
                if collision_detect():
                    game_over = True
                if len(snake) == grid_x_amount*grid_y_amount:
                    game_won = True
                if not (game_won or game_over):
                    new_fruit_x, new_fruit_y = fruit_validity_checker()
                    fruit.x = new_fruit_x
                    fruit.y = new_fruit_y
            else:
                snake.pop()
                if collision_detect():
                    game_over = True
                    
        else:
            game_over = True

    if not (game_over or game_won):
        for snake_part in snake:
            pygame.draw.rect(screen, "green", snake_part)

    pygame.display.flip()

pygame.quit()
