import pygame,sys,random
from pygame.math import Vector2


def game_over():
    pygame.quit()
    sys.exit()


class MAIN:
    def __init__(self):
        self.snake=SNAKE()
        self.fruit=FRUIT()
    def update(self,key):
        self.snake.move_snake()
        self.snake.change_direction(key)
        self.check_collision()
        self.check_fail()
    def draw_elements(self):
        self.fruit.draw_fruit()
        self.snake.draw_snake()
    def check_collision(self):
        if self.fruit.pos == self.snake.body[0]:
            self.fruit.randomize()
            self.snake.add_block()
    def check_fail(self):
        if (not (0<= self.snake.body[0].x<cell_number) or
                not (0<= self.snake.body[0].y<cell_number)):
            game_over()
        for block in self.snake.body[1:]:
            if block==self.snake.body[0]:
                game_over()


class SNAKE:
    def __init__(self):
        self.body=[Vector2(5,10),Vector2(4,10),Vector2(3,10)]
        self.direction=Vector2(1,0)
        self.new_block=False
    def draw_snake(self):
        for block in self.body:
            snake_rect = pygame.Rect(int(block.x * cell_size), int(block.y * cell_size), cell_size, cell_size)
            pygame.draw.rect(screen, (0, 0, 255), snake_rect)
    def move_snake(self):
        if self.new_block:
            body_copy=self.body[:]
            self.new_block=False
        else:
            body_copy=self.body[:-1]
        body_copy.insert(0,body_copy[0]+self.direction)
        self.body=body_copy[:]
    def change_direction(self,key):
        match key:
            case pygame.K_UP if self.direction.y!=1:
                self.direction = Vector2(0, -1)
            case pygame.K_DOWN if self.direction.y!=-1:
                self.direction = Vector2(0, 1)
            case pygame.K_LEFT if self.direction.x!=1:
                self.direction = Vector2(-1, 0)
            case pygame.K_RIGHT if self.direction.x!=-1:
                self.direction = Vector2(1, 0)
    def add_block(self):
        self.new_block=True



class FRUIT:
    def __init__(self):
        self.randomize()

    def draw_fruit(self):
        fruit_rect=pygame.Rect(int(self.pos.x*cell_size),int(self.pos.y*cell_size),cell_size,cell_size)
        pygame.draw.rect(screen,(126,166,114),fruit_rect)
    def randomize(self):
        self.x = random.randint(0, cell_number - 1)
        self.y = random.randint(0, cell_number - 1)
        self.pos = Vector2(self.x, self.y)

pygame.init()
cell_size=40
cell_number=20
main_game=MAIN()

screen=pygame.display.set_mode((cell_number*cell_size,cell_number*cell_size))
pygame.display.set_caption("Snake Game")
running=True
SCREEN_UPDATE=pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE,150)
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==SCREEN_UPDATE:
            main_game.update(event.type)
        if event.type==pygame.KEYDOWN:
            main_game.update(event.key)

    screen.fill((0,0,0))
    main_game.draw_elements()
    pygame.display.flip()

game_over()
