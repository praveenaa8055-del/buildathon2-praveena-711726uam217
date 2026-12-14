"""
My Buildathon 2 project (Pygame)
TODO: change this line to your game's name

Run (terminal inside the project-pygame folder):
    python game.py

This boilerplate already works: a start screen, a player you move with the arrow keys,
and a game-over screen. Fill in the TODOs to turn it into YOUR game.

Game states:  "start"  ->  SPACE  ->  "playing"  ->  (your rule)  ->  "game_over"  ->  SPACE  ->  "playing"
"""
import random      # for random positions: random.randint(0, WIDTH - 40)

import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")          # TODO: your game's name
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours (R, G, B). TODO: choose your own
BG = (24, 26, 38)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)

PLAYER_SPEED = 7


def reset_game():
    """Set every game variable back to its starting value (start and restart)."""
    global player, score, bullets,rocks, rock_timer
    rocks = []
    rock_timer = 0
    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 50)
    score = 0
    bullets = []
    # TODO: reset your own variables here too (list of enemies, lives, timer...)
    # Remember to add their names to the "global" line above.


def draw_text(text, the_font, color, center_y):
    """Draw text centred horizontally at height center_y."""
    surface = the_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(WIDTH // 2, center_y)))


reset_game()
state = "start"
running = True

# ---------- Game loop ----------
while running:
    # ===== 1. EVENTS =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"
            elif state == "playing":
                bullets.append(
                    pygame.Rect(player.centerx - 3, player.top, 6, 14)
                )
        # TEMPORARY: press Q to test the game-over screen. Remove it when you add your own rule.
        if event.type == pygame.KEYDOWN and event.key == pygame.K_q and state == "playing":
            state = "game_over"

    # ===== 2. UPDATE =====
    if state == "playing":
        rock_timer += 1

        if rock_timer >= 45:
            rock_timer = 0
            rocks.append(pygame.Rect(random.randint(0, WIDTH - 40), -40, 40, 40))

        for rock in rocks[:]:
            rock.y += 4

            if rock.top > HEIGHT:
                rocks.remove(rock)
                continue

            if player.colliderect(rock):
                state = "game_over"
            
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED
        player.clamp_ip(screen.get_rect())      # stay inside the window

        for bullet in bullets[:]:
             bullet.y-= 10

             if bullet.bottom < 0:
                bullets.remove(bullet)
        
        for bullet in bullets[:]:
            for rock in rocks[:]:
                if bullet.colliderect(rock):
                    bullets.remove(bullet)
                    rocks.remove(rock)
                    score += 1
                    break
        # TODO: move your objects (falling items, enemies, bullets...)
        # TODO: check collisions with player.colliderect(other_rect)
        # TODO: change the score:  score += 1
        # TODO: your game-over rule, e.g.  if lives == 0: state = "game_over"

    # ===== 3. DRAW =====
    screen.fill(BG)

    if state == "start":
        draw_text("Space Shooter", big_font, GOLD, 230)              # TODO: your game's name
        draw_text("Arrow keys to move", font, WHITE, 320)      # TODO: your instructions
        draw_text("Press SPACE to start", font, WHITE, 370)

    elif state == "playing":
        for rock in rocks:
            pygame.draw.ellipse(screen, (180, 180, 180), rock)
        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)
        for bullet in bullets:
            pygame.draw.rect(screen, GOLD, bullet)
        # TODO: draw your objects here
        screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))

    else:  # game_over
        draw_text("GAME OVER", big_font, (255, 90, 90), 230)
        draw_text(f"Score: {score}", font, WHITE, 320)
        draw_text("Press SPACE to play again", font, WHITE, 370)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
