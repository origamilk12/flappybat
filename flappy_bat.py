import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 400
WINDOW_HEIGHT = 600
GRAVITY = 0.25
FLAP_STRENGTH = -7
PIPE_SPEED = 3
PIPE_GAP = 200
PIPE_FREQUENCY = 1500  # milliseconds

# Colors
BLACK = (0, 0, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)

# Create the game window
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Flappy Bat')
clock = pygame.time.Clock()

class Bat:
    def __init__(self):
        self.x = WINDOW_WIDTH // 3
        self.y = WINDOW_HEIGHT // 2
        self.velocity = 0
        # Temporary rectangle for the bat
        self.rect = pygame.Rect(self.x, self.y, 30, 30)
    
    def flap(self):
        self.velocity = FLAP_STRENGTH
    
    def update(self):
        self.velocity += GRAVITY
        self.y += self.velocity
        self.rect.y = self.y
    
    def draw(self):
        # Temporary bat visualization
        pygame.draw.rect(screen, PURPLE, self.rect)

class Pipe:
    def __init__(self):
        self.gap_y = random.randint(200, WINDOW_HEIGHT - 200)
        self.x = WINDOW_WIDTH
        self.width = 50
        self.passed = False
        
        # Create rectangles for top and bottom pipes
        self.top_pipe = pygame.Rect(self.x, 0, self.width, self.gap_y - PIPE_GAP // 2)
        self.bottom_pipe = pygame.Rect(self.x, self.gap_y + PIPE_GAP // 2, 
                                     self.width, WINDOW_HEIGHT)
    
    def update(self):
        self.x -= PIPE_SPEED
        self.top_pipe.x = self.x
        self.bottom_pipe.x = self.x
    
    def draw(self):
        # Temporary pipe visualization
        pygame.draw.rect(screen, ORANGE, self.top_pipe)
        pygame.draw.rect(screen, ORANGE, self.bottom_pipe)

class Game:
    def __init__(self):
        self.bat = Bat()
        self.pipes = []
        self.score = 0
        self.game_over = False
        self.last_pipe = pygame.time.get_ticks()
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not self.game_over:
                    self.bat.flap()
                if event.key == pygame.K_r and self.game_over:
                    self.__init__()
    
    def update(self):
        if not self.game_over:
            self.bat.update()
            
            # Generate new pipes
            current_time = pygame.time.get_ticks()
            if current_time - self.last_pipe > PIPE_FREQUENCY:
                self.pipes.append(Pipe())
                self.last_pipe = current_time
            
            # Update pipes and check for score
            for pipe in self.pipes[:]:
                pipe.update()
                if pipe.x + pipe.width < 0:
                    self.pipes.remove(pipe)
                if not pipe.passed and pipe.x < self.bat.x:
                    pipe.passed = True
                    self.score += 1
            
            # Check collisions
            if self.bat.y < 0 or self.bat.y + self.bat.rect.height > WINDOW_HEIGHT:
                self.game_over = True
            
            for pipe in self.pipes:
                if (pipe.top_pipe.colliderect(self.bat.rect) or 
                    pipe.bottom_pipe.colliderect(self.bat.rect)):
                    self.game_over = True
    
    def draw(self):
        screen.fill(BLACK)
        self.bat.draw()
        for pipe in self.pipes:
            pipe.draw()
        
        # Draw score
        font = pygame.font.Font(None, 36)
        score_text = font.render(f'Score: {self.score}', True, PURPLE)
        screen.blit(score_text, (10, 10))
        
        if self.game_over:
            game_over_text = font.render('Game Over! Press R to Restart', True, ORANGE)
            text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2))
            screen.blit(game_over_text, text_rect)
        
        pygame.display.flip()

def main():
    game = Game()
    
    while True:
        game.handle_events()
        game.update()
        game.draw()
        clock.tick(60)

if __name__ == '__main__':
    main()