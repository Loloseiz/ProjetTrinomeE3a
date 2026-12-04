"""Help screen: rules of the game and meaning of the colors."""
import pygame

from .button import Button
from .constants import (
    BUTTON_HEIGHT,
    HELP_TEXT_LEFT,
    HELP_TEXT_TOP,
    HELP_TITLE_TOP,
    MAIN_MENU_BUTTON_WIDTH,
    MARGIN,
    TEXT_COLOR,
)

# An empty string leaves a blank line
HELP_LINES = [
    "But : laisser à l'adversaire 2 pions seulement, ou aucun déplacement possible.",
    "",
    "1. Chacun à son tour place un de ses 9 pions sur un point libre.",
    "2. Une fois tous les pions placés, on déplace un pion vers un point libre voisin.",
    "3. Avec 3 pions restants, un joueur peut sauter sur n'importe quel point libre.",
    "4. Aligner 3 pions (un moulin) permet de prendre un pion adverse.",
    "    Un pion dans un moulin est protégé, sauf s'ils le sont tous.",
    "",
    "Contour vert : case possible        Contour rouge : pion prenable",
    "Contour bleu : pion sélectionné    Ligne orange : moulin",
    "Carré violet : dernier coup (trait fin : départ, épais : arrivée)",
]


class HelpScreen:
    """Rules, with a button to go back to the main menu."""

    def __init__(self, screen, on_back):
        rect = pygame.Rect(0, 0, MAIN_MENU_BUTTON_WIDTH, BUTTON_HEIGHT)
        rect.midbottom = (screen.get_width() // 2, screen.get_height() - 2 * MARGIN)
        self.back_button = Button(rect, "Retour", on_back)

    def handle_event(self, event):
        self.back_button.handle_event(event)

    def draw(self, screen, title_font, text_font):
        title = title_font.render("Aide", True, TEXT_COLOR)
        screen.blit(title, title.get_rect(center=(screen.get_width() // 2, HELP_TITLE_TOP)))
        for index, line in enumerate(HELP_LINES):
            surface = text_font.render(line, True, TEXT_COLOR)
            screen.blit(surface, (HELP_TEXT_LEFT, HELP_TEXT_TOP + index * 2 * text_font.get_linesize()))
        self.back_button.draw(screen, text_font)
