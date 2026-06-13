# Pieces file
import pygame
import constants

# Stores the classes for the all the chess pieces


# Base class for chess pieces to inherit from
class Piece:

    # Holds the path to respective colors of the pieces
    # Overidden by inherited classes
    WHITE_IMG = None
    BLACK_IMG = None

    def __init__(self, start_x, start_y, color, grid):
        # Stores x and y values based on the chess board grid
        # Min = 0, Max = 8
        self.x = start_x
        self.y = start_y
        self.color = color
        self.moved = False
        self.valid_moves = self.get_valid_moves(grid)

        # Loads image
        path = self.WHITE_IMG if color == constants.Color.WHITE else self.BLACK_IMG
        self.piece_img = pygame.transform.smoothscale(
            pygame.image.load(path).convert_alpha(),
            (100, 100)
        )

    
    def get_valid_moves(self, grid):
        pass # Replace with different piece functionalities in child classes


    # Returns all valid moves based on x and y direction
    def get_directional_moves(self, grid, x_dir, y_dir, limit = 1000):
        current_x, current_y = self.x, self.y

        for _ in range(limit):
            # If it's out of the board
            if current_x + x_dir > 7 or current_x + x_dir < 0:
                break
            elif current_y + y_dir > 7 or current_y + y_dir < 0:
                break
            

            # If it's empty
            if grid[current_y+y_dir][current_x+x_dir] is None:
                self.valid_moves.append((current_y+y_dir, current_x+x_dir))
                current_x += x_dir
                current_y += y_dir
            
            # If it's a piece that isn't the moving piece's color
            elif grid[current_y+y_dir][current_x+x_dir].color != self.color:
                self.valid_moves.append((current_y+y_dir, current_x+x_dir))
                break

            else:
                break


    def draw(self, surface):
        surface.blit(self.piece_img, (
            self.x * constants.TILE_SIZE + constants.EDGE_SIZE,
            self.y * constants.TILE_SIZE + constants.EDGE_SIZE
            ))


# Pawn class 
class Pawn(Piece):
    WHITE_IMG = constants.WHITE_PAWN
    BLACK_IMG = constants.BLACK_PAWN

    def get_valid_moves(self, grid):
        self.valid_moves = []

        # Gets direction of movement
        direction = 0
        if self.color == constants.Color.WHITE:
            direction = -1
        else:
            direction = 1

        # Checks if pawn can move forward
        if grid[self.y+direction][self.x] is None:
            if not self.moved:
                self.valid_moves.append((self.y+direction, self.x))
                if grid[self.y+(direction*2)][self.x] is None:
                    self.valid_moves.append((self.y+(direction*2), self.x)) # Can move twice on first move
            else:
                self.valid_moves.append((self.y+direction, self.x))
        

        # Checks if pawn can diagonally take a piece
        if self.x + 1 <= 7 and grid[self.y+direction][self.x+1] is not None: 
            if grid[self.y+direction][self.x+1].color != self.color:
                self.valid_moves.append((self.y+direction, self.x+1))

        if self.x - 1 >= 0 and grid[self.y+direction][self.x-1] is not None:
            if grid[self.y+direction][self.x-1].color != self.color:
                self.valid_moves.append((self.y+direction, self.x-1))
    

# Bishop class
class Bishop(Piece):
    WHITE_IMG = constants.WHITE_BISHOP
    BLACK_IMG = constants.BLACK_BISHOP

    def get_valid_moves(self, grid):
        self.valid_moves = []

        self.get_directional_moves(grid, -1, 1) # Up-right diagonal
        self.get_directional_moves(grid, -1, -1) # Up-left diagonal 
        self.get_directional_moves(grid, 1, 1) # Down-right diagonal
        self.get_directional_moves(grid, 1, -1) # Down-left diagonal
        


# King class
class King(Piece):
    WHITE_IMG = constants.WHITE_KING
    BLACK_IMG = constants.BLACK_KING

    def get_valid_moves(self, grid):
        self.valid_moves = []

        self.get_directional_moves(grid, -1, 1, 1) # Up-right diagonal
        self.get_directional_moves(grid, -1, -1, 1) # Up-left diagonal 
        self.get_directional_moves(grid, 1, 1, 1) # Down-right diagonal
        self.get_directional_moves(grid, 1, -1, 1) # Down-left diagonal

        self.get_directional_moves(grid, 0, -1, 1) # Up
        self.get_directional_moves(grid, 0, 1, 1) # Down
        self.get_directional_moves(grid, 1, 0, 1) # Right
        self.get_directional_moves(grid, -1, 0, 1) # Left

        # Handles whether one of the moves is in checkmate
        for row in grid:
            for piece in row:
                if piece is not None and piece.color is not None and piece.valid_moves is not None:
                    if piece.color == self.color: continue

                    # Checks every position in the valid moves
                    for pos in piece.valid_moves:
                        if pos in self.valid_moves:
                            # Adds a boolean to determine whether the king can't move there
                            index = self.valid_moves.index(pos)

                            self.valid_moves[index] = \
                                (self.valid_moves[index][0], 
                                self.valid_moves[index][1], True)

# Knight class
class Knight(Piece):
    WHITE_IMG = constants.WHITE_KNIGHT
    BLACK_IMG = constants.BLACK_KNIGHT

    def get_valid_moves(self, grid):
        self.valid_moves = []

        self.get_directional_moves(grid, -1, -2, 1) # Up 2, left 1
        self.get_directional_moves(grid, 1, -2, 1) # Up 2, right 1
        self.get_directional_moves(grid, -2, -1, 1) # Left 2, up 1
        self.get_directional_moves(grid, -2, 1, 1) # Left 2, down 1
        self.get_directional_moves(grid, -1, 2, 1) # Down 2, left 1
        self.get_directional_moves(grid, 1, 2, 1) # Down 2, right 1
        self.get_directional_moves(grid, 2, 1, 1) # Right 2, down 1
        self.get_directional_moves(grid, 2, -1, 1) # Right 2, up 1

# Queen class
class Queen(Piece):
    WHITE_IMG = constants.WHITE_QUEEN
    BLACK_IMG = constants.BLACK_QUEEN

    def get_valid_moves(self, grid):
        self.valid_moves = []

        self.get_directional_moves(grid, -1, 1) # Up-right diagonal
        self.get_directional_moves(grid, -1, -1) # Up-left diagonal 
        self.get_directional_moves(grid, 1, 1) # Down-right diagonal
        self.get_directional_moves(grid, 1, -1) # Down-left diagonal

        self.get_directional_moves(grid, 0, -1) # Up
        self.get_directional_moves(grid, 0, 1) # Down
        self.get_directional_moves(grid, 1, 0) # Right
        self.get_directional_moves(grid, -1, 0) # Left

# Rook class
class Rook(Piece):
    WHITE_IMG = constants.WHITE_ROOK
    BLACK_IMG = constants.BLACK_ROOK

    def get_valid_moves(self, grid):
        self.valid_moves = []

        self.get_directional_moves(grid, -1, 0) # Left
        self.get_directional_moves(grid, 1, 0) # Right
        self.get_directional_moves(grid, 0, -1) # Up
        self.get_directional_moves(grid, 0, 1) # Down
