import pygame
import random
from typing import Tuple, List

# Константы игрового поля
CELL_SIZE = 20
FIELD_WIDTH = 640 // CELL_SIZE  # 32
FIELD_HEIGHT = 480 // CELL_SIZE  # 24
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480

class GameObject:
    
    
    def __init__(self, position: Tuple[int, int], body_color: Tuple[int, int, int]):
        
        self.position = position
        self.body_color = body_color
    
    def draw(self, surface: pygame.Surface):
        """Абстрактный метод для отрисовки объекта."""
        pass

class Apple(GameObject):
    
    
    def __init__(self):
        """Инициализирует яблоко и устанавливает случайную позицию."""
        super().__init__((0, 0), (255, 0, 0))  # Красный цвет
        self.randomize_position()
    
    def randomize_position(self):
        
        x = random.randint(0, FIELD_WIDTH - 1) * CELL_SIZE
        y = random.randint(0, FIELD_HEIGHT - 1) * CELL_SIZE
        self.position = (x, y)
    
    def draw(self, surface: pygame.Surface):
       
        rect = pygame.Rect(self.position[0], self.position[1], CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(surface, self.body_color, rect)
        pygame.draw.rect(surface, (93, 37, 0), rect, 1)  # Темная обводка

class Snake(GameObject):
    
    
    def __init__(self):
        """Инициализирует змейку в начальном состоянии."""
        self.length = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]  # Центр экрана
        self.direction = pygame.math.Vector2(1, 0)  # Вправо по умолчанию
        self.next_direction = None
        self.body_color = (0, 255, 0)  # Зеленый цвет
    
    def get_head_position(self) -> Tuple[int, int]:
       
        return self.positions[0]
    
    def update_direction(self):
        """Обновляет текущее направление на основе следующего направления."""
        if self.next_direction:
            self.direction = self.next_direction.copy()
            self.next_direction = None
    
    def move(self):
       
        # Вычисляем новую позицию головы
        head = self.get_head_position()
        new_head = pygame.math.Vector2(head)
        new_head.x += self.direction.x * CELL_SIZE
        new_head.y += self.direction.y * CELL_SIZE
        
        # Телепортация через стены
        new_head.x = new_head.x % SCREEN_WIDTH
        new_head.y = new_head.y % SCREEN_HEIGHT
        
        self.positions.insert(0, (int(new_head.x), int(new_head.y)))
        
        # Удаляем хвост, если змейка не растет
        if len(self.positions) > self.length:
            self.positions.pop()
    
    def reset(self):
        """Сбрасывает змейку в начальное состояние."""
        self.length = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = pygame.math.Vector2(1, 0)
        self.next_direction = None
    
    def draw(self, surface: pygame.Surface):
        
        for position in self.positions:
            rect = pygame.Rect(position[0], position[1], CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(surface, self.body_color, rect)
            pygame.draw.rect(surface, (93, 216, 228), rect, 1)
    
    def handle_keys(self, event: pygame.event.Event):
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and self.direction.y != 1:
                self.next_direction = pygame.math.Vector2(0, -1)
            elif event.key == pygame.K_DOWN and self.direction.y != -1:
                self.next_direction = pygame.math.Vector2(0, 1)
            elif event.key == pygame.K_LEFT and self.direction.x != 1:
                self.next_direction = pygame.math.Vector2(-1, 0)
            elif event.key == pygame.K_RIGHT and self.direction.x != -1:
                self.next_direction = pygame.math.Vector2(1, 0)

def main():
    """Основной игровой цикл."""
    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption('Изгиб Питона')
    
    # Создаем игровые объекты
    surface = pygame.Surface(screen.get_size())
    surface = surface.convert()
    snake = Snake()
    apple = Apple()
    
    font = pygame.font.SysFont("monospace", 16)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            snake.handle_keys(event)
        
        clock.tick(15)  # скорость
        
        snake.update_direction()
        snake.move()
        
        # Проверка съедания яблока
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position()
        
        # Проверка столкновения с собой
        head_pos = snake.get_head_position()
        if head_pos in snake.positions[1:]:
            snake.reset()
        
        # Отрисовка
        surface.fill((0, 0, 0))  # Черный фон
        snake.draw(surface)
        apple.draw(surface)
        
        # Отображение счета
        score_text = font.render(f'Длина: {snake.length}', True, (255, 255, 255))
        surface.blit(score_text, (5, 10))
        
        screen.blit(surface, (0, 0))
        pygame.display.update()

if __name__ == '__main__':
    main()
