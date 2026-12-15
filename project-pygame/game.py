
import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BREAKOUT - Arcade Game")

clock = pygame.time.Clock()

# Colors
BLACK = (15, 15, 30)
WHITE = (255, 255, 255)
RED = (255, 70, 70)
ORANGE = (255, 150, 50)
YELLOW = (255, 220, 50)
GREEN = (70, 220, 100)
BLUE = (70, 150, 255)
PURPLE = (180, 90, 255)
CYAN = (50, 220, 220)

# Fonts
font = pygame.font.SysFont("Arial", 25, bold=True)
big_font = pygame.font.SysFont("Arial", 55, bold=True)

# Paddle settings
paddle_width = 110
paddle_height = 15
paddle_speed = 8

# Ball settings
ball_radius = 9
ball_speed_x = 4
ball_speed_y = -4

# Game variables
score = 0
lives = 3
game_over = False
won = False
game_started = False

# Paddle
paddle = pygame.Rect(
    WIDTH // 2 - paddle_width // 2,
    HEIGHT - 50,
    paddle_width,
    paddle_height
)

# Ball
ball = pygame.Rect(
    WIDTH // 2 - ball_radius,
    HEIGHT - 70,
    ball_radius * 2,
    ball_radius * 2
)

# Brick settings
brick_rows = 5
brick_cols = 10
brick_width = 72
brick_height = 22
brick_gap = 6

brick_colors = [RED, ORANGE, YELLOW, GREEN, BLUE]

bricks = []

def create_bricks():
    bricks.clear()

    for row in range(brick_rows):
        for col in range(brick_cols):
            x = 25 + col * (brick_width + brick_gap)
            y = 70 + row * (brick_height + brick_gap)

            brick = pygame.Rect(
                x, y, brick_width, brick_height
            )

            bricks.append((brick, brick_colors[row]))

def reset_ball():
    global ball_speed_x, ball_speed_y, game_started

    ball.centerx = paddle.centerx
    ball.bottom = paddle.top - 5

    ball_speed_x = random.choice([-4, 4])
    ball_speed_y = -4

    game_started = False

def reset_game():
    global score, lives, game_over, won

    score = 0
    lives = 3
    game_over = False
    won = False

    paddle.centerx = WIDTH // 2

    create_bricks()
    reset_ball()

def draw_text(text, font_obj, color, x, y):
    image = font_obj.render(text, True, color)
    screen.blit(image, (x, y))

def handle_ball_collision():
    global ball_speed_x, ball_speed_y, score, won

    # Wall collision
    if ball.left <= 0 or ball.right >= WIDTH:
        ball_speed_x *= -1

    if ball.top <= 0:
        ball_speed_y *= -1

    # Paddle collision
    if ball.colliderect(paddle) and ball_speed_y > 0:
        ball_speed_y *= -1

        offset = (ball.centerx - paddle.centerx) / (paddle_width / 2)
        ball_speed_x = offset * 6

    # Brick collision
    for brick, color in bricks[:]:
        if ball.colliderect(brick):
            bricks.remove((brick, color))
            ball_speed_y *= -1
            score += 10
            break

    if len(bricks) == 0:
        won = True

# Create bricks
create_bricks()
reset_ball()

# Main game loop
running = True

while running:

    clock.tick(60)

    # Event handling
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_SPACE:
                if game_over or won:
                    reset_game()
                else:
                    game_started = True

    # Keyboard input
    keys = pygame.key.get_pressed()

    if not game_over and not won:

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            paddle.x -= paddle_speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            paddle.x += paddle_speed

        # Keep paddle inside screen
        paddle.left = max(0, paddle.left)
        paddle.right = min(WIDTH, paddle.right)

        if not game_started:
            ball.centerx = paddle.centerx
            ball.bottom = paddle.top - 5

        else:
            ball.x += int(round(ball_speed_x))
            ball.y += int(round(ball_speed_y))

            handle_ball_collision()

            # Ball falls below screen
            if ball.top > HEIGHT:
                lives -= 1

                if lives <= 0:
                    game_over = True
                else:
                    reset_ball()

    # Drawing
    screen.fill(BLACK)

    # Draw title
    draw_text("BREAKOUT", big_font, WHITE, 290, 10)

    # Draw score and lives
    draw_text(f"SCORE: {score}", font, CYAN, 25, 550)
    draw_text(f"LIVES: {lives}", font, YELLOW, 660, 550)

    # Draw bricks
    for brick, color in bricks:
        pygame.draw.rect(screen, color, brick, border_radius=4)
        pygame.draw.rect(screen, WHITE, brick, 1, border_radius=4)

    # Draw paddle
    pygame.draw.rect(
        screen, CYAN, paddle, border_radius=8
    )

    # Draw ball
    pygame.draw.circle(
        screen, WHITE, ball.center, ball_radius
    )

    # Start message
    if not game_started and not game_over and not won:
        message = font.render(
            "PRESS SPACE TO START", True, WHITE
        )
        screen.blit(
            message,
            message.get_rect(center=(WIDTH // 2, HEIGHT - 100))
        )

    # Game over screen
    if game_over:
        message = big_font.render(
            "GAME OVER", True, RED
        )
        screen.blit(
            message,
            message.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        )

        draw_text(
            "PRESS SPACE TO RESTART",
            font, WHITE, 245, HEIGHT // 2 + 30
        )

    # Winning screen
    if won:
        message = big_font.render(
            "YOU WIN!", True, GREEN
        )
        screen.blit(
            message,
            message.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        )

        draw_text(
            f"FINAL SCORE: {score}",
            font, WHITE, 315, HEIGHT // 2 + 30
        )

        draw_text(
            "PRESS SPACE TO PLAY AGAIN",
            font, WHITE, 230, HEIGHT // 2 + 70
        )

    pygame.display.flip()

pygame.quit()
sys.exit()
