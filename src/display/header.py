"""Header at the top center of the screen: current turn, then the scores."""
from .constants import ICON_TEXT_SPACING, MARGIN, PLAYER_ICON_RADIUS, TEXT_COLOR
from .player_panel import draw_color_icon


def draw_header(screen, font, current_player, player_1, player_2):
    """Draw the current turn (with its color) and the score of each player."""
    center_x = screen.get_width() // 2
    line_height = font.get_linesize()

    # Line 1: colored icon + "Tour : Jaune (J1)", centered as a whole
    turn_surface = font.render(
        f"Tour : {current_player.color_name} ({current_player.name})", True, TEXT_COLOR
    )
    icon_width = 2 * PLAYER_ICON_RADIUS
    total_width = icon_width + ICON_TEXT_SPACING + turn_surface.get_width()
    left = center_x - total_width // 2
    turn_center_y = MARGIN + line_height // 2

    draw_color_icon(screen, current_player.color, (left + PLAYER_ICON_RADIUS, turn_center_y))
    turn_rect = turn_surface.get_rect(midleft=(left + icon_width + ICON_TEXT_SPACING, turn_center_y))
    screen.blit(turn_surface, turn_rect)

    # Line 2: "J1  0 - 0  J2"
    score_surface = font.render(
        f"{player_1.name}  {player_1.score} - {player_2.score}  {player_2.name}", True, TEXT_COLOR
    )
    score_rect = score_surface.get_rect(midtop=(center_x, MARGIN + line_height))
    screen.blit(score_surface, score_rect)
