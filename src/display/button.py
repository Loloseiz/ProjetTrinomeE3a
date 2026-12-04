"""Clickable button."""
import pygame

from .constants import (
    BUTTON_BORDER_RADIUS,
    BUTTON_BORDER_WIDTH,
    BUTTON_COLOR,
    BUTTON_HOVER_COLOR,
    LINE_COLOR,
    TEXT_COLOR,
)


class Button:
    """A rectangle with a label that runs an action when clicked."""

    def __init__(self, rect, label, action):
        self.rect = rect          # pygame.Rect: position and size of the button
        self.label = label        # text written on the button
        self.action = action      # function called on click (no argument)

    def is_hovered(self, mouse_pos):
        """Return True if the mouse is over the button."""
        return self.rect.collidepoint(mouse_pos)

    def handle_event(self, event):
        """Run the action if the event is a left click on the button."""
        if (event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1            # 1 = left mouse button
                and self.is_hovered(event.pos)):
            self.action()

    def draw(self, screen, font):
        """Draw the button, lighter or darker depending on the mouse."""
        hovered = self.is_hovered(pygame.mouse.get_pos())
        color = BUTTON_HOVER_COLOR if hovered else BUTTON_COLOR

        pygame.draw.rect(screen, color, self.rect, border_radius=BUTTON_BORDER_RADIUS)
        pygame.draw.rect(screen, LINE_COLOR, self.rect, BUTTON_BORDER_WIDTH, border_radius=BUTTON_BORDER_RADIUS)

        text = font.render(self.label, True, TEXT_COLOR)
        screen.blit(text, text.get_rect(center=self.rect.center))
