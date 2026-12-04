"""Main menu shown when the game starts: title and a column of buttons."""
import pygame

from .button import Button
from .constants import (
    BUTTON_HEIGHT,
    BUTTON_SPACING,
    GAME_TITLE,
    MAIN_MENU_BUTTON_WIDTH,
    MAIN_MENU_TOP,
    TEXT_COLOR,
    TITLE_TOP,
)


class MainMenu:
    """Title at the top and buttons centered horizontally, from top to bottom."""

    def __init__(self, screen, entries):
        """entries: list of (label, action) pairs, in display order."""
        left = (screen.get_width() - MAIN_MENU_BUTTON_WIDTH) // 2
        self.buttons = []
        for index, (label, action) in enumerate(entries):
            top = MAIN_MENU_TOP + index * (BUTTON_HEIGHT + BUTTON_SPACING)
            rect = pygame.Rect(left, top, MAIN_MENU_BUTTON_WIDTH, BUTTON_HEIGHT)
            self.buttons.append(Button(rect, label, action))

    def handle_event(self, event):
        for button in self.buttons:
            button.handle_event(event)

    def draw(self, screen, title_font, button_font):
        title = title_font.render(GAME_TITLE, True, TEXT_COLOR)
        screen.blit(title, title.get_rect(center=(screen.get_width() // 2, TITLE_TOP)))
        for button in self.buttons:
            button.draw(screen, button_font)
