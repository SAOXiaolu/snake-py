import pygame
import random

pygame.init()

SCREEN_WIDTH = 700
SCREEN_HEIGHT = 600
SNAKE_SIZE = 20
FPS = 60
MOVE_DELAY = 100 

PINK = (255, 182, 193)
GREEN = (34, 139, 34)
BRIGHT_GREEN = (50, 205, 50)
RED = (220, 20, 60)
BLACK = (30, 30, 30)
GRAY = (240, 240, 240)
DARK_YELLOW = (228, 128, 16)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

def get_font(size):
    return pygame.font.SysFont('Bauhaus 93', size)

def text_draw(text, font, color, y, center_x=True):
    img = font.render(text, True, color)
    if center_x:
        x = (SCREEN_WIDTH - img.get_width()) // 2
    else:
        x = 15
    screen.blit(img, (x, y))

class Food:
    def __init__(self, snake_body):
        self.spawn(snake_body)

    def spawn(self, snake_body):
        while True:
            self.x = random.randrange(0, SCREEN_WIDTH, SNAKE_SIZE)
            self.y = random.randrange(0, SCREEN_HEIGHT, SNAKE_SIZE)
            self.rect = pygame.Rect(self.x, self.y, SNAKE_SIZE, SNAKE_SIZE)
            if (self.x, self.y) not in snake_body:
                break

    def draw(self):
        pygame.draw.ellipse(screen, RED, self.rect)

def draw_grid():
    for x in range(0, SCREEN_WIDTH, SNAKE_SIZE):
        pygame.draw.line(screen, GRAY, (x, 0), (x, SCREEN_HEIGHT))
    for y in range(0, SCREEN_HEIGHT, SNAKE_SIZE):
        pygame.draw.line(screen, GRAY, (0, y), (SCREEN_WIDTH, y))

def main():
    menu = 0 
    running = True
    god_mode = False
    
    score = 0
    high_score = 0 
    
    snake_body = [(100, 100), (80, 100), (60, 100)]
    direction = (SNAKE_SIZE, 0)
    input_queue = []
    last_move_time = 0
    food = Food(snake_body)

    while running:
        clock.tick(FPS)
        screen.fill(PINK)
        current_time = pygame.time.get_ticks()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYDOWN:
                if menu != 1 and event.key == pygame.K_g:
                    god_mode = not god_mode
                
                if menu != 1 and event.key == pygame.K_SPACE:
                    snake_body = [(100, 100), (80, 100), (60, 100)]
                    direction = (SNAKE_SIZE, 0)
                    input_queue = []
                    score = 0
                    menu = 1
                
                if menu == 1:
                    if event.key == pygame.K_k:
                        menu = 2
                        if score > high_score: high_score = score

                    if (event.key == pygame.K_UP or event.key == pygame.K_w) and direction != (0, SNAKE_SIZE):
                        input_queue.append((0, -SNAKE_SIZE))
                    elif (event.key == pygame.K_DOWN or event.key == pygame.K_s) and direction != (0, -SNAKE_SIZE):
                        input_queue.append((0, SNAKE_SIZE))
                    elif (event.key == pygame.K_LEFT or event.key == pygame.K_a) and direction != (SNAKE_SIZE, 0):
                        input_queue.append((-SNAKE_SIZE, 0))
                    elif (event.key == pygame.K_RIGHT or event.key == pygame.K_d) and direction != (-SNAKE_SIZE, 0):
                        input_queue.append((SNAKE_SIZE, 0))

        if menu == 1:
            draw_grid()
            food.draw()

            if current_time - last_move_time > MOVE_DELAY:
                if input_queue:
                    direction = input_queue.pop(0)
                
                new_x = snake_body[0][0] + direction[0]
                new_y = snake_body[0][1] + direction[1]

                if god_mode:
                    new_x %= SCREEN_WIDTH
                    new_y %= SCREEN_HEIGHT
                    new_head = (new_x, new_y)
                else:
                    new_head = (new_x, new_y)
                    if (new_x < 0 or new_x >= SCREEN_WIDTH or
                        new_y < 0 or new_y >= SCREEN_HEIGHT or
                        new_head in snake_body):
                        menu = 2
                        if score > high_score: high_score = score

                if menu == 1: 
                    snake_body.insert(0, new_head)
                    if new_head == (food.x, food.y):
                        score += 10
                        food.spawn(snake_body)
                    else:
                        snake_body.pop()
                last_move_time = current_time

            for i, part in enumerate(snake_body):
                color = GREEN if i == 0 else BRIGHT_GREEN
                pygame.draw.rect(screen, color, (part[0], part[1], SNAKE_SIZE, SNAKE_SIZE))
            
            m_str = "GHOST" if god_mode else "NORMAL"
            text_draw(f"Score: {score} | {m_str}", get_font(30), BLACK, 10, center_x=False)

        elif menu == 0:
            text_draw("SNAKE GAME", get_font(80), DARK_YELLOW, 180)
            text_draw(f"Mode: {'GHOST (No Death)' if god_mode else 'NORMAL'}", get_font(35), BLACK, 280)
            text_draw("Press 'G' to change Mode", get_font(25), BLACK, 320)
            text_draw("Press SPACE to Start", get_font(40), BLACK, 380)

        elif menu == 2:
            text_draw("GAME OVER", get_font(80), RED, 150)
            text_draw(f"Score: {score}  High: {high_score}", get_font(35), BLACK, 270)
            text_draw("Press 'G' to Change Mode", get_font(25), BLACK, 340)
            text_draw("Press SPACE to Restart", get_font(35), BLACK, 400)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()