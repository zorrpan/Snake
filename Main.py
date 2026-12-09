import pygame
import random as rd

pygame.init()
width = 600
height = 600
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
running = True

# Snake stuff

snake_head = pygame.Rect((width//2), (height//2), 30, 30)
snake = []
snake.append(snake_head)

# Fruit stuff
fruit_rd_x = (rd.randint(0, 19)*30)
fruit_rd_y = (rd.randint(0, 19)*30)
fruit = pygame.Rect(fruit_rd_x, fruit_rd_y, 30, 30)

x = 0
y = 0
speed = 30

time_passed = 0
game_over = False

while running:
    dt = clock.tick(60) / 1000
    time_passed += dt

    screen.fill((0, 0, 0))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    pygame.draw.rect(screen, "white", fruit)

    # Snake controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and x != speed:
        x = -speed
        y = 0
    if keys[pygame.K_RIGHT] and x != -speed:
        x = speed
        y = 0
    if keys[pygame.K_UP] and y != speed:
        x = 0
        y = -speed
    if keys[pygame.K_DOWN] and y != -speed:
        x = 0
        y = speed

    if game_over:
        for snake_part in snake:
            pygame.draw.rect(screen, "red", snake_part)

    if time_passed > 0.150 and not game_over:
        time_passed = 0
        new_x = snake[0].x + x
        new_y = snake[0].y + y

        if 0 <= new_x < width and 0 <= new_y < height:
            snake.insert(0, pygame.Rect(new_x, new_y, 30, 30))
            if len(snake) > 2:
                for i in range(1, len(snake)):
                    if (snake[0].x == snake[i].x and snake[0].y == snake[i].y):
                        game_over = True
            if new_x == fruit.x and new_y == fruit.y:
                new_fruit_x = rd.randint(0, 19) * 30
                new_fruit_y = rd.randint(0, 19) * 30
                while pygame.Rect(new_fruit_x, new_fruit_y, 30, 30) in snake:
                    new_fruit_x = rd.randint(0, 19) * 30
                    new_fruit_y = rd.randint(0, 19) * 30
                fruit.x = new_fruit_x
                fruit.y = new_fruit_y
            else:
                snake.pop()
        else:
            game_over = True

    if not game_over:
        for snake_part in snake:
            pygame.draw.rect(screen, "green", snake_part)

    pygame.display.flip()

pygame.quit()
