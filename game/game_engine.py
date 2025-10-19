import pygame
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)
        self.winning_score = 5  # Default winning score

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        # Move the ball
        self.ball.move()

        # Check paddle collisions
        self.ball.check_collision(self.player, self.ai)

        # Check scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.ball.reset()

        # Move AI paddle
        self.ai.auto_track(self.ball, self.height)

    def render(self, screen):
        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        # Draw scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))

    # ✅ Check if game over and show winner
    def check_game_over(self, screen):
        winner_text = ""
        if self.player_score >= self.winning_score:
            winner_text = "Player Wins!"
        elif self.ai_score >= self.winning_score:
            winner_text = "AI Wins!"

        if winner_text:
            # Show final score card
            self.show_final_score(screen, winner_text)
            # Then show replay options
            self.show_replay_options(screen)

    # ✅ Final score card
    def show_final_score(self, screen, winner_text):
        screen.fill(BLACK)
        font_big = pygame.font.SysFont("Arial", 60)
        font_small = pygame.font.SysFont("Arial", 40)

        # Winner
        winner_surface = font_big.render(winner_text, True, WHITE)
        winner_rect = winner_surface.get_rect(center=(self.width//2, self.height//2 - 80))
        screen.blit(winner_surface, winner_rect)

        # Scores
        player_score_surface = font_small.render(f"Player Score: {self.player_score}", True, WHITE)
        ai_score_surface = font_small.render(f"AI Score: {self.ai_score}", True, WHITE)

        screen.blit(player_score_surface, (self.width//2 - player_score_surface.get_width()//2, self.height//2))
        screen.blit(ai_score_surface, (self.width//2 - ai_score_surface.get_width()//2, self.height//2 + 50))

        pygame.display.flip()
        pygame.time.delay(2000)  # 2-second pause before replay options

    # ✅ Show replay menu and handle input
    def show_replay_options(self, screen):
        menu_font = pygame.font.SysFont("Arial", 40)
        option_text = [
            "Press 3 for Best of 3",
            "Press 5 for Best of 5",
            "Press 7 for Best of 7",
            "Press ESC to Exit"
        ]

        waiting = True
        while waiting:
            screen.fill(BLACK)
            for i, text in enumerate(option_text):
                text_surface = menu_font.render(text, True, WHITE)
                text_rect = text_surface.get_rect(center=(self.width//2, self.height//2 - 80 + i*60))
                screen.blit(text_surface, text_rect)
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        self.winning_score = 2  # Best of 3 → first to 2
                        waiting = False
                    elif event.key == pygame.K_5:
                        self.winning_score = 3  # Best of 5 → first to 3
                        waiting = False
                    elif event.key == pygame.K_7:
                        self.winning_score = 4  # Best of 7 → first to 4
                        waiting = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()

        # Reset game state for replay
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.player.y = self.height // 2 - self.player.height // 2
        self.ai.y = self.height // 2 - self.ai.height // 2
