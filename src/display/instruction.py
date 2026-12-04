"""Instruction of the turn, written under the panel of the current player."""
from .constants import MARGIN, TEXT_COLOR
from .player_panel import LEFT

PLACE_TEXT = "Placez un pion"
MOVE_TEXT = "Déplacez un pion"
CAPTURE_TEXT = "Prenez un pion adverse"
PANEL_LINES = 3          # number of lines of a player panel


def draw_instruction(screen, font, panel_font, text, side):
    """Draw the instruction below the left or right player panel."""
    surface = font.render(text, True, TEXT_COLOR)
    y = MARGIN + PANEL_LINES * panel_font.get_linesize() + MARGIN
    if side == LEFT:
        rect = surface.get_rect(topleft=(MARGIN, y))
    else:
        rect = surface.get_rect(topright=(screen.get_width() - MARGIN, y))
    screen.blit(surface, rect)
