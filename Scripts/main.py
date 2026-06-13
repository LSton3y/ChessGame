# Main file
import pygame
import constants
import board
import game

# Handles the main game loop


# Main chess game class
class Chess:

    def __init__(self):
        # Initialize Pygame and mixer for sound
        pygame.init()
        pygame.mixer.init()

        # Initialises window
        self.surface = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("Chess Game")

        # Initialises classes
        self.board = board.Board()
        self.game = game.Game(self.board)


        # Miscs variables
        self.clock = pygame.time.Clock()
        self.running = True
    


    # Handles input
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.game.handle_click(*event.pos)


    # Draws the sprites and screen
    def draw_screen(self):
        self.surface.fill((255, 255, 255))
        self.board.draw(self.surface)
        pygame.display.flip()


    # Main game loop
    def run(self):
        while self.running:
            self.clock.tick(constants.FPS)
            self.handle_events()
            self.draw_screen()
        pygame.quit()


if __name__ == "__main__":
    chess = Chess()
    chess.run()