"""Drawing of the game board: squares, segments, dots, pieces and highlights."""
import pygame

from .constants import (
    BACKGROUND_COLOR,
    BLACK_COLOR,
    BLACK_PIECE,
    BOARD_OFFSET_Y,
    CENTER_INDEX,
    CLICK_RADIUS,
    DOT_RADIUS,
    GAP,
    GHOST_ALPHA,
    GRID_SIZE,
    HIGHLIGHT_RADIUS,
    HIGHLIGHT_WIDTH,
    LAST_MOVE_COLOR,
    LAST_MOVE_END_WIDTH,
    LAST_MOVE_HALF_SIDE,
    LAST_MOVE_START_WIDTH,
    LINE_COLOR,
    LINE_WIDTH,
    MILL_COLOR,
    MILL_WIDTH,
    NO_CELL,
    PIECE_OUTLINE,
    PIECE_RADIUS,
    SQUARE_COUNT,
    WHITE_COLOR,
    WHITE_PIECE,
)


def cell_to_pixel(screen, row, col):
    """Return the (x, y) pixel position of the grid cell (row, col)."""
    center_x = screen.get_width() // 2
    center_y = screen.get_height() // 2 + BOARD_OFFSET_Y   # shifted down for the header
    x = center_x + (col - CENTER_INDEX) * GAP   # the column gives x
    y = center_y + (row - CENTER_INDEX) * GAP   # the row gives y
    return (x, y)


def draw_squares(screen):
    """Draw the 3 squares; square k has its top-left corner on cell (k, k)."""
    for k in range(SQUARE_COUNT):
        left, top = cell_to_pixel(screen, k, k)
        side = (GRID_SIZE - 1 - 2 * k) * GAP
        pygame.draw.rect(screen, LINE_COLOR, pygame.Rect(left, top, side, side), LINE_WIDTH)


def draw_segments(screen):
    """Draw the 4 segments linking the inner square to the outer square."""
    center_x, center_y = cell_to_pixel(screen, CENTER_INDEX, CENTER_INDEX)
    pygame.draw.line(screen, LINE_COLOR, (center_x, center_y + GAP), (center_x, center_y + GAP * SQUARE_COUNT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (center_x, center_y - GAP), (center_x, center_y - GAP * SQUARE_COUNT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (center_x + GAP, center_y), (center_x + GAP * SQUARE_COUNT, center_y), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (center_x - GAP, center_y), (center_x - GAP * SQUARE_COUNT, center_y), LINE_WIDTH)


def draw_dot(screen, board):
    """Draw a dot on each of the 24 playable cells (every cell that is not -1)."""
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if board.grid[row][col] != NO_CELL:
                pygame.draw.circle(screen, LINE_COLOR, cell_to_pixel(screen, row, col), DOT_RADIUS)


def draw_mills(screen, mills):
    """Color the line of each mill; a mill is a list of 3 (row, col) cells."""
    for cells in mills:
        # min and max are the two ends, for a horizontal or a vertical line
        start = cell_to_pixel(screen, *min(cells))
        end = cell_to_pixel(screen, *max(cells))
        pygame.draw.line(screen, MILL_COLOR, start, end, MILL_WIDTH)


def draw_last_move(screen, last_move):
    """Draw a square around the cells of the last move.

    last_move is (start, end); start is None when a piece has just been placed.
    """
    if last_move is None:
        return
    start, end = last_move
    side = 2 * LAST_MOVE_HALF_SIDE
    for cell, width in ((start, LAST_MOVE_START_WIDTH), (end, LAST_MOVE_END_WIDTH)):
        if cell is not None:
            square = pygame.Rect(0, 0, side, side)
            square.center = cell_to_pixel(screen, *cell)
            pygame.draw.rect(screen, LAST_MOVE_COLOR, square, width)


def draw_ghost_piece(screen, cell, color):
    """Draw a see-through piece on a cell, to preview a move."""
    size = 2 * PIECE_RADIUS
    ghost = pygame.Surface((size, size), pygame.SRCALPHA)
    rgba = pygame.Color(color)
    rgba.a = GHOST_ALPHA
    pygame.draw.circle(ghost, rgba, (PIECE_RADIUS, PIECE_RADIUS), PIECE_RADIUS)
    center = cell_to_pixel(screen, *cell)
    # Hide the black dot first, otherwise it darkens the see-through piece
    pygame.draw.circle(screen, BACKGROUND_COLOR, center, PIECE_RADIUS)
    screen.blit(ghost, ghost.get_rect(center=center))


def draw_pieces(screen, board):
    """Draw the pieces that are on the board."""
    colors = {WHITE_PIECE: WHITE_COLOR, BLACK_PIECE: BLACK_COLOR}
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            color = colors.get(board.grid[row][col])
            if color is not None:
                center = cell_to_pixel(screen, row, col)
                pygame.draw.circle(screen, color, center, PIECE_RADIUS)
                pygame.draw.circle(screen, LINE_COLOR, center, PIECE_RADIUS, PIECE_OUTLINE)


def draw_highlights(screen, cells, color):
    """Draw an outline of the given color around each (row, col) cell."""
    for row, col in cells:
        pygame.draw.circle(screen, color, cell_to_pixel(screen, row, col), HIGHLIGHT_RADIUS, HIGHLIGHT_WIDTH)


def pixel_to_cell(screen, board, position):
    """Return the playable (row, col) under the pixel position, or None."""
    x, y = position
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if board.grid[row][col] != NO_CELL:
                cell_x, cell_y = cell_to_pixel(screen, row, col)
                if (x - cell_x) ** 2 + (y - cell_y) ** 2 <= CLICK_RADIUS ** 2:
                    return (row, col)
    return None


def draw_board(screen, board, mills=()):
    """Draw the whole board, the mills and the pieces."""
    draw_squares(screen)
    draw_segments(screen)
    draw_dot(screen, board)
    draw_mills(screen, mills)          # under the pieces
    draw_pieces(screen, board)
