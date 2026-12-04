"""End of game: veil over the board, winner, and two buttons."""
import pygame

from .button import Button
from .constants import (
    BACKGROUND_COLOR,
    BUTTON_HEIGHT,
    BUTTON_SPACING, 
    END_BUTTONS_TOP,
    END_MESSAGE_TOP,
    MAIN_MENU_BUTTON_WIDTH,
    OVERLAY_ALPHA,
    TEXT_COLOR,
)


class EndScreen:
    """Shown on top of the game once there is a winner."""

    def __init__(self, screen, on_replay, on_menu):
        left = (screen.get_width() - MAIN_MENU_BUTTON_WIDTH) // 2
        entries = [("Rejouer", on_replay), ("Menu principal", on_menu)]
        self.buttons = []
        for index, (label, action) in enumerate(entries):
            top = END_BUTTONS_TOP + index * (BUTTON_HEIGHT + BUTTON_SPACING)
            rect = pygame.Rect(left, top, MAIN_MENU_BUTTON_WIDTH, BUTTON_HEIGHT)
            self.buttons.append(Button(rect, label, action))

    def handle_event(self, event):
        for button in self.buttons:
            button.handle_event(event)

    def draw(self, screen, title_font, button_font, winner):
        veil = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        color = pygame.Color(BACKGROUND_COLOR)
        color.a = OVERLAY_ALPHA
        veil.fill(color)
        screen.blit(veil, (0, 0))

        message = title_font.render(f"{winner.color_name} ({winner.name}) gagne !", True, TEXT_COLOR)
        screen.blit(message, message.get_rect(center=(screen.get_width() // 2, END_MESSAGE_TOP)))
        for button in self.buttons:
            button.draw(screen, button_font)
