import pytest

from snake_game import Direction, Field, Position, Snake


class TestSnakeFieldIntegration:
    @pytest.fixture
    def field(self):
        return Field(10, 10)

    @pytest.fixture
    def snake(self):
        return Snake(Position(5, 5))

    def test_snake_inside_field(self, field, snake):
        head = snake.get_head()

        assert field.is_inside(head) is True

    def test_snake_moves_to_edge(self, field, snake):
        for _ in range(4):
            snake.move()
        head = snake.get_head()

        assert head.x == 9
        assert field.is_inside(head) is True

    def test_snake_leaves_field(self, field, snake):
        for _ in range(5):
            snake.move()
        head = snake.get_head()

        assert head.x == 10
        assert field.is_inside(head) is False

    def test_snake_at_left_edge(self, field):
        snake = Snake(Position(0, 5))
        snake.set_direction(Direction.UP)
        snake.move()
        snake.set_direction(Direction.LEFT)
        snake.move()
        head = snake.get_head()

        assert head.x == -1
        assert field.is_inside(head) is False

    def test_all_corners(self, field):
        corners = [
            Position(0, 0),
            Position(9, 0),
            Position(0, 9),
            Position(9, 9),
        ]

        for corner in corners:
            assert field.is_inside(corner) is True
