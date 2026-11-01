import pytest

from snake_game import Direction, Game, GameState, Position


class TestGameFieldIntegration:
    @pytest.fixture
    def game(self):
        return Game(10, 10)

    def test_game_over_on_left_wall(self, game):
        game.snake.body = [
            Position(0, 5),
            Position(1, 5),
            Position(2, 5),
        ]
        game.snake.direction = Direction.LEFT
        game.snake.pending_direction = Direction.LEFT
        game.update()

        assert game.get_state() == GameState.GAME_OVER

    def test_game_over_on_right_wall(self, game):
        game.snake.body = [
            Position(9, 5),
            Position(8, 5),
            Position(7, 5),
        ]
        game.snake.direction = Direction.RIGHT
        game.snake.pending_direction = Direction.RIGHT
        game.update()

        assert game.get_state() == GameState.GAME_OVER

    def test_game_over_on_top_wall(self, game):
        game.snake.body = [
            Position(5, 0),
            Position(5, 1),
            Position(5, 2),
        ]
        game.snake.direction = Direction.UP
        game.snake.pending_direction = Direction.UP
        game.update()

        assert game.get_state() == GameState.GAME_OVER

    def test_game_over_on_bottom_wall(self, game):
        game.snake.body = [
            Position(5, 9),
            Position(5, 8),
            Position(5, 7),
        ]
        game.snake.direction = Direction.DOWN
        game.snake.pending_direction = Direction.DOWN
        game.update()

        assert game.get_state() == GameState.GAME_OVER

    def test_no_game_over_inside(self, game):
        game.update()

        assert game.get_state() == GameState.RUNNING
