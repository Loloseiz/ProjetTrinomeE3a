"""Player panels shown in the top-left (J1) and top-right (J2) corners."""
from dataclasses import dataclass

import pygame

from .constants import (
    LINE_COLOR,
    MARGIN,
    PLAYER_ICON_OUTLINE,
    PLAYER_ICON_RADIUS,
    TEXT_COLOR,
)

LEFT = "left"
RIGHT = "right"


@dataclass
class PlayerInfo:
    """What the display needs to know about a player.

    The front only reads these values: the game logic (back-end) is the one
    that updates them.
    """
    name: str             # "J1" or "J2"
    color: str            # color of the player's pieces
    color_name: str       # name of that color, shown in the header ("Jaune")
    pieces_in_hand: int   # pieces not placed on the board yet
    captured: int         # pieces taken from the opponent
    score: int = 0        # games won


def draw_player_panel(screen, font, player, side):
    """Draw the panel of a player in the top-left or top-right corner."""
    lines = [
        player.name,
        f"Jetons : {player.pieces_in_hand}",
        f"Pris : {player.captured}",
    ]
    line_height = font.get_linesize()
    icon_space = 2 * PLAYER_ICON_RADIUS + MARGIN // 2   # room for the icon next to the name

    for index, text in enumerate(lines):
        surface = font.render(text, True, TEXT_COLOR)
        y = MARGIN + index * line_height

        # The first line (the name) leaves room for the colored icon.
        offset = icon_space if index == 0 else 0

        if side == LEFT:
            rect = surface.get_rect(topleft=(MARGIN + offset, y))
        else:
            rect = surface.get_rect(topright=(screen.get_width() - MARGIN - offset, y))
        screen.blit(surface, rect)

    draw_player_icon(screen, player, side, MARGIN + line_height // 2)


def draw_player_icon(screen, player, side, center_y):
    """Draw a circle of the player's color next to its name."""
    if side == LEFT:
        center_x = MARGIN + PLAYER_ICON_RADIUS
    else:
        center_x = screen.get_width() - MARGIN - PLAYER_ICON_RADIUS

    draw_color_icon(screen, player.color, (center_x, center_y))


def draw_color_icon(screen, color, center):
    """Draw a filled circle of the given color with a dark outline."""
    pygame.draw.circle(screen, color, center, PLAYER_ICON_RADIUS)
    pygame.draw.circle(screen, LINE_COLOR, center, PLAYER_ICON_RADIUS, PLAYER_ICON_OUTLINE)