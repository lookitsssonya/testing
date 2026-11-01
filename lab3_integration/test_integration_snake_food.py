import pytest

from snake_game import Food, FoodType, Position, Snake


class TestSnakeFoodIntegration:
    @pytest.fixture
    def snake(self):
        return Snake(Position(5, 5))

    @pytest.fixture
    def food(self):
        return Food(10, 10)

    def test_food_avoids_snake(self, food, snake):
        for _ in range(50):
            food.spawn(snake.get_body())

            assert food.get_position() not in snake.get_body()

    def test_food_on_snake_path(self, food, snake):
        head = snake.get_head()
        food.position = Position(head.x + 1, head.y)

        assert food.get_position() == Position(6, 5)

        snake.move()

        assert snake.get_head() == food.get_position()

    def test_snake_grows_after_food(self, food, snake):
        old_len = len(snake.get_body())
        head = snake.get_head()
        food.position = Position(head.x + 1, head.y)

        snake.move()
        if snake.get_head() == food.get_position():
            snake.grow()

        assert len(snake.get_body()) == old_len + 1

    def test_food_type_apple(self, food):
        food.type = FoodType.APPLE

        assert food.type == FoodType.APPLE

    def test_food_type_bonus(self, food):
        food.type = FoodType.BONUS

        assert food.type == FoodType.BONUS
