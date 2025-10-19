import pygame
import random
import os

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

        # Initialize mixer
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        # Load sounds
        self.sounds = {
            "paddle": pygame.mixer.Sound(os.path.join("sounds", "paddle_hit.wav")),
            "wall": pygame.mixer.Sound(os.path.join("sounds", "wall_bounce.wav")),
            "score": pygame.mixer.Sound(os.path.join("sounds", "score.wav"))
        }

    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Wall bounce
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            self.sounds["wall"].play()  # play wall bounce sound

    def check_collision(self, player, ai):
        ball_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        player_rect = pygame.Rect(player.x, player.y, player.width, player.height)
        ai_rect = pygame.Rect(ai.x, ai.y, ai.width, ai.height)

        # Collision with player paddle (left)
        if ball_rect.colliderect(player_rect):
            self.x = player.x + player.width
            self.velocity_x = abs(self.velocity_x)
            self.sounds["paddle"].play()  # play paddle hit

        # Collision with AI paddle (right)
        elif ball_rect.colliderect(ai_rect):
            self.x = ai.x - self.width
            self.velocity_x = -abs(self.velocity_x)
            self.sounds["paddle"].play()  # play paddle hit

    def reset(self):
        # Play score sound
        self.sounds["score"].play()

        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
