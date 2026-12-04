"""Temporary message shown in the bottom-right corner."""
import pygame

from .constants import MARGIN, NOTIFICATION_DURATION_MS, TEXT_COLOR


class Notification:
    """Short message shown in the bottom-right corner for a few seconds."""

    def __init__(self):
        self.text = ""
        self.shown_at = 0         # time (ms) when the message was shown

    def show(self, text):
        self.text = text
        self.shown_at = pygame.time.get_ticks()

    def draw(self, screen, font):
        elapsed = pygame.time.get_ticks() - self.shown_at
        if not self.text or elapsed > NOTIFICATION_DURATION_MS:
            return
        surface = font.render(self.text, True, TEXT_COLOR)
        rect = surface.get_rect(bottomright=(screen.get_width() - MARGIN, screen.get_height() - MARGIN))
        screen.blit(surface, rect)
