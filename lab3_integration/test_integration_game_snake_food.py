import pytest

from snake_game import FoodType, Game, Position


class TestGameSnakeFoodIntegration:
    @pytest.fixture
    def game(self):
        return Game(20, 20)

    def test_game_creates_snake_and_food(self, game):
        assert game.snake is not None
        assert game.food is not None
        assert len(game.snake.get_body()) == 3
        assert game.food.get_position() is not None

    def test_game_eat_apple_increases_score(self, game):
        head = game.snake.get_head()
        game.food.position = Position(head.x + 1, head.y)
        game.food.type = FoodType.APPLE
        old_score = game.get_score()
        game.update()

        assert game.get_score() == old_score + 10

    def test_game_eat_bonus_increases_score(self, game):
        head = game.snake.get_head()
        game.food.position = Position(head.x + 1, head.y)
        game.food.type = FoodType.BONUS
        old_score = game.get_score()
        game.update()

        assert game.get_score() == old_score + 25

    def test_game_grows_snake_after_food(self, game):
        head = game.snake.get_head()
        game.food.position = Position(head.x + 1, head.y)
        old_len = len(game.snake.get_body())
        game.update()

        assert len(game.snake.get_body()) == old_len + 1

    def test_game_spawns_new_food(self, game):
        head = game.snake.get_head()
        game.food.position = Position(head.x + 1, head.y)
        old_food_pos = game.food.get_position()
        game.update()

        assert game.food.get_position() != old_food_pos
