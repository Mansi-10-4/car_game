import pygame
import random
from PIL import Image


# Initialize pygame
pygame.init()

# Set up the screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Racing Game")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)

# Load player car image
player_car = pygame.Surface((50, 100))
player_car.fill(RED)

# Define car parameters
car_width = 50
car_height = 100
car_x = WIDTH // 2 - car_width // 2
car_y = HEIGHT - car_height - 10
car_speed = 5

# Setup AI cars
ai_car_width = 50
ai_car_height = 100
ai_car_speed = 3
ai_cars = []

# Create some AI cars at random positions
def create_ai_cars(num_cars):
    global ai_cars
    ai_cars = []
    for _ in range(num_cars):
        x_pos = random.randint(0, WIDTH - ai_car_width)
        y_pos = random.randint(-1000, -100)  # Start off-screen
        ai_cars.append([x_pos, y_pos])

# Draw the track
def draw_track():
    pygame.draw.rect(screen, WHITE, (50, 0, WIDTH - 100, HEIGHT))
    pygame.draw.rect(screen, BLACK, (50, 0, 5, HEIGHT))  # Left boundary
    pygame.draw.rect(screen, BLACK, (WIDTH - 50, 0, 5, HEIGHT))  # Right boundary

# Move the player's car
def move_player(keys):
    global car_x, car_y
    if keys[pygame.K_LEFT] and car_x > 50:  # Left arrow
        car_x -= car_speed
    if keys[pygame.K_RIGHT] and car_x < WIDTH - 50 - car_width:  # Right arrow
        car_x += car_speed

# Move AI cars
def move_ai_cars():
    global ai_cars
    for car in ai_cars:
        car[1] += ai_car_speed
        if car[1] > HEIGHT:
            car[1] = random.randint(-1000, -100)
            car[0] = random.randint(50, WIDTH - ai_car_width)

# Check for collisions
def check_collisions():
    global car_x, car_y
    for car in ai_cars:
        if car[0] < car_x + car_width and car[0] + ai_car_width > car_x:
            if car[1] < car_y + car_height and car[1] + ai_car_height > car_y:
                return True
    return False

# Main game loop
def game_loop():
    global car_x, car_y, ai_cars
    clock = pygame.time.Clock()
    run_game = True
    create_ai_cars(5)  # Create 5 AI cars
    
    while run_game:
        screen.fill(BLACK)  # Fill screen with black
        draw_track()  # Draw the track
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run_game = False
        
        # Get keys pressed
        keys = pygame.key.get_pressed()
        move_player(keys)
        move_ai_cars()
        
        # Draw player's car
        screen.blit(player_car, (car_x, car_y))
        
        # Draw AI cars
        for ai_car in ai_cars:
            pygame.draw.rect(screen, GREEN, (ai_car[0], ai_car[1], ai_car_width, ai_car_height))
        
        # Check for collisions
        if check_collisions():
            print("Collision Detected! Game Over!")
            run_game = False
        
        pygame.display.update()  # Update the display
        clock.tick(60)  # 60 FPS

# Start the game loop
game_loop()

# Quit pygame
pygame.quit()
