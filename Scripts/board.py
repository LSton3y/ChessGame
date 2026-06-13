# Board file
import pygame
from pieces import Pawn, Bishop, King, Knight, Queen, Rook
import constants 

# Handles the board representation and rendering


class Board:

    def __init__(self):
        self.board_img = pygame.transform.smoothscale(
            pygame.image.load(constants.BACKGROUND).convert_alpha(),
            (constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT)
        )
        self.selected_piece = None
        self.setup()
    
    # Setups the board to have all the right pieces
    def setup(self):
        self.grid = [[None] * 8 for _ in range(8)]

        # Stores all the classes of the pieces in the back row
        back_row = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]

        # Sets up the back row
        for col, piece in enumerate(back_row):
            self.grid[0][col] = piece(col, 0, constants.Color.BLACK, self.grid)
            self.grid[7][col] = piece(col, 7, constants.Color.WHITE, self.grid)
        
        # Sets up the pawns
        for col in range(8):
            self.grid[1][col] = Pawn(col, 1, constants.Color.BLACK, self.grid)
            self.grid[6][col] = Pawn(col, 6, constants.Color.WHITE, self.grid)
        

    # Draws all the pieces on the board to the screen
    def draw(self, surface):
        # Draws board and pieces
        surface.blit(self.board_img, (0, 0))
        for row in self.grid:
            for piece in row:
                if piece is not None:
                    piece.draw(surface)
        
        # Draws highlighted square on selected square
        if self.selected_piece is not None:
            highlight = pygame.Surface((constants.TILE_SIZE, constants.TILE_SIZE), pygame.SRCALPHA)
            highlight.fill((255, 255, 0, 100))  # yellow, semi-transparent
            surface.blit(highlight, (self.selected_piece.x * constants.TILE_SIZE + constants.EDGE_SIZE, 
                                    self.selected_piece.y * constants.TILE_SIZE + constants.EDGE_SIZE))
        
        # Draws circle on possible moves
        if self.selected_piece is not None:
            for pos in self.selected_piece.valid_moves:
                row, col = pos[0], pos[1]
                color = (0, 0, 0, 100)

                # If the piece can't move into that pos
                if len(pos) > 2:
                    color = (255, 0, 0, 100)

                circles = pygame.Surface((constants.TILE_SIZE, constants.TILE_SIZE), pygame.SRCALPHA)
                pygame.draw.circle(
                    circles,
                    color,
                    (constants.TILE_SIZE // 2, constants.TILE_SIZE // 2),
                    constants.TILE_SIZE // 5
                )
                surface.blit(circles, (col * constants.TILE_SIZE + constants.EDGE_SIZE,
                                       row * constants.TILE_SIZE + constants.EDGE_SIZE))
        

    
    # Tries to move piece to certain position
    def try_move(self, piece, target_row, target_col):
        if ((target_row, target_col)) not in piece.valid_moves:
            return False

        # Changes values in the grid
        self.grid[piece.y][piece.x] = None
        self.grid[target_row][target_col] = self.selected_piece

        # Changes values of the selected piece
        self.selected_piece.x = target_col
        self.selected_piece.y = target_row
        self.selected_piece.moved = True
        self.selected_piece.get_valid_moves(self.grid)

        # Handles promotion
        if isinstance(self.selected_piece, Pawn) and (self.selected_piece.y == 7 \
        or self.selected_piece.y == 0):
            self.grid[target_row][target_col] = Queen(
                target_col, target_row, self.selected_piece.color, self.grid) # Auto sets to queen

        self.selected_piece = None
        return True
    
    
    # Gets the cell the mouse is currently hovering over
    def get_cell_from_mouse(self, mouse_x, mouse_y):
        row = int((mouse_y - constants.EDGE_SIZE) // constants.TILE_SIZE)
        col = int((mouse_x - constants.EDGE_SIZE) // constants.TILE_SIZE)
        return row, col