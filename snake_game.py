import random
from dataclasses import dataclass
from enum import Enum
from typing import List, Optional, Tuple


class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


class GameState(Enum):
    RUNNING = 1
    PAUSED = 2
    GAME_OVER = 3


class FoodType(Enum):
    APPLE = 1
    BONUS = 2


@dataclass
class Position:
    x: int
    y: int

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))


class Snake:
    def __init__(self, start_pos: Position):
        self.body: List[Position] = [
            start_pos,
            Position(start_pos.x - 1, start_pos.y),
            Position(start_pos.x - 2, start_pos.y),
        ]
        self.direction = Direction.RIGHT
        self.pending_direction = Direction.RIGHT

    def move(self) -> None:
        self.direction = self.pending_direction
        head = self.body[0]
        dx, dy = self.direction.value
        new_head = Position(head.x + dx, head.y + dy)
        self.body.insert(0, new_head)
        self.body.pop()

    def grow(self) -> None:
        tail = self.body[-1]
        self.body.append(Position(tail.x, tail.y))

    def get_head(self) -> Position:
        return self.body[0]

    def get_body(self) -> List[Position]:
        return self.body.copy()

    def check_self_collision(self) -> bool:
        head = self.body[0]
        return head in self.body[1:]

    def set_direction(self, direction: Direction) -> None:
        opposite = {
            Direction.UP: Direction.DOWN,
            Direction.DOWN: Direction.UP,
            Direction.LEFT: Direction.RIGHT,
            Direction.RIGHT: Direction.LEFT,
        }
        if direction != opposite.get(self.direction):
            self.pending_direction = direction


class Food:
    def __init__(self, field_width: int, field_height: int):
        self.field_width = field_width
        self.field_height = field_height
        self.position: Optional[Position] = None
        self.type = FoodType.APPLE

    def spawn(self, occupied: List[Position]) -> None:
        free_cells = []
        for x in range(self.field_width):
            for y in range(self.field_height):
                pos = Position(x, y)
                if pos not in occupied:
                    free_cells.append(pos)

        if free_cells:
            self.position = random.choice(free_cells)
            self.type = random.choice([FoodType.APPLE, FoodType.BONUS])

    def get_position(self) -> Optional[Position]:
        return self.position


class Field:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

    def is_inside(self, pos: Position) -> bool:
        return 0 <= pos.x < self.width and 0 <= pos.y < self.height

    def get_size(self) -> Tuple[int, int]:
        return (self.width, self.height)


class Game:
    def __init__(self, width: int = 20, height: int = 20):
        self.field = Field(width, height)
        self.snake = Snake(Position(width // 2, height // 2))
        self.food = Food(width, height)
        self.score = 0
        self.state = GameState.RUNNING
        self.speed = 10
        self.food.spawn(self.snake.get_body())

    def start(self) -> None:
        self.state = GameState.RUNNING

    def pause(self) -> None:
        if self.state == GameState.RUNNING:
            self.state = GameState.PAUSED
        elif self.state == GameState.PAUSED:
            self.state = GameState.RUNNING

    def restart(self) -> None:
        self.__init__(self.field.width, self.field.height)

    def handle_input(self, direction: Direction) -> None:
        if self.state == GameState.RUNNING:
            self.snake.set_direction(direction)

    def update(self) -> None:
        if self.state != GameState.RUNNING:
            return

        self.snake.move()

        if not self.field.is_inside(self.snake.get_head()):
            self.game_over()
            return

        if self.snake.check_self_collision():
            self.game_over()
            return

        if self.food.get_position() == self.snake.get_head():
            self.snake.grow()
            points = 10 if self.food.type == FoodType.APPLE else 25
            self.score += points
            self.food.spawn(self.snake.get_body())

    def check_collision(self) -> bool:
        head = self.snake.get_head()
        if not self.field.is_inside(head):
            return True
        if self.snake.check_self_collision():
            return True
        return False

    def game_over(self) -> None:
        self.state = GameState.GAME_OVER

    def get_score(self) -> int:
        return self.score

    def get_state(self) -> GameState:
        return self.state
